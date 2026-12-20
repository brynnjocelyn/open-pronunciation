"""Check a local field recorder ZIP without extracting or transmitting recordings."""

import argparse
import io
import json
import math
import sys
import wave
import zipfile
from array import array

from .recorder import studies


def inspect_pcm(data, rate, frames):
    with wave.open(io.BytesIO(data), "rb") as source:
        if (
            source.getnchannels(),
            source.getsampwidth(),
            source.getframerate(),
            source.getnframes(),
        ) != (1, 2, rate, frames):
            raise ValueError("Inconsistent WAV format or duration")
        raw = source.readframes(frames)
    if len(raw) != 2 * frames:
        raise ValueError("Missing PCM frames")
    samples = array("h", raw)
    if sys.byteorder == "big":
        samples.byteswap()
    peak = max(map(abs, samples))
    rms = math.sqrt(sum(x * x for x in samples) / frames)
    warnings = []
    if frames < rate / 2:
        warnings.append("short")
    if frames >= rate * 20:
        warnings.append("time_limit")
    if peak < 328:
        warnings.append("quiet")
    if peak >= 32735:
        warnings.append("near_full_scale")
    return {
        "seconds": round(frames / rate, 3),
        "rms_dbfs": round(20 * math.log10(rms / 32768), 2) if rms else None,
        "flags": warnings,
    }


def check(path):
    with zipfile.ZipFile(path) as archive:
        items = archive.infolist()
        if (
            len(items) != len(set(archive.namelist()))
            or "manifest.json" not in archive.namelist()
        ):
            raise ValueError("Missing manifest or duplicate filenames")
        if archive.getinfo("manifest.json").file_size > 65536:
            raise ValueError("Oversized manifest")
        manifest = json.loads(archive.read("manifest.json"))
        if manifest.get("version") != 1 or not manifest.get("takes"):
            raise ValueError("Expected a version 1 recording with at least one take")
        study = manifest["study"]
        prompts = studies()[study]["prompts"]
        todo = {f"{p['id']}-{i}.wav" for p in prompts for i in [1, 2]}
        results = {}
        for take in manifest["takes"]:
            name = f"{take['id']}-{take['round']}.wav"
            if name not in todo or name not in archive.namelist():
                raise ValueError("Unknown, duplicate or missing take")
            todo.remove(name)
            rate, frames = take["rate"], take["frames"]
            if (
                type(rate) is not int
                or type(frames) is not int
                or not 8000 <= rate <= 192000
                or not 0 < frames <= 20 * rate
                or archive.getinfo(name).file_size != 44 + 2 * frames
            ):
                raise ValueError("Expected a recorder PCM file of at most 20 seconds")
            results[name] = inspect_pcm(archive.read(name), rate, frames)
        if len(items) != len(results) + 1:
            raise ValueError("Unexpected extra files")
    return {
        "study": study,
        "kept": len(results),
        "remaining": len(todo),
        "takes": results,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    args = parser.parse_args()
    try:
        print(json.dumps(check(args.path), indent=2))
    except (
        ValueError,
        KeyError,
        TypeError,
        AttributeError,
        zipfile.BadZipFile,
        wave.Error,
        EOFError,
        OSError,
    ) as e:
        parser.error(f"Invalid recording pack ({e})")
