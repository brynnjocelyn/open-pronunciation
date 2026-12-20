"""Exercise two optional local engines. No service is required by the library."""

import json
import subprocess
import wave
from pathlib import Path

from openpron import Resolver

from .demo import post

LINES = [
    "Where do you live? The concert is live.",
    "This is my routine every morning. I read the paper.",
    "Here is what happened yesterday. I read the paper.",
    "Please record the record.",
    "Restart the wireless router. Use the plunge router.",
]


def main():
    out = Path("dist/voices")
    out.mkdir(exist_ok=True, parents=True)
    for dialect, voice in [("en-US", "af_heart"), ("en-GB", "bf_emma")]:
        r = Resolver(dialect=dialect)
        lines = []
        for line in LINES:
            marked = r.render(line, format="misaki")
            phones = json.loads(
                post("dev/phonemize", {"language": voice[0], "text": marked})
            )["phonemes"]
            rest = phones
            for d in r.resolve(line):
                if d.reading:
                    if d.reading.misaki not in rest:
                        raise ValueError((marked, phones, d))
                    rest = rest.split(d.reading.misaki, 1)[1]
            print(dialect, phones)
            lines.append(marked)
        sound = post(
            "v1/audio/speech",
            {
                "input": " ".join(lines),
                "model": "kokoro",
                "voice": voice,
                "response_format": "mp3",
                "stream": False,
            },
        )
        (out / f"kokoro-{dialect}.mp3").write_bytes(sound)
        spoken = " ".join(r.render(line, format="espeak") for line in LINES)
        cmd = ["espeak-ng", "-v", dialect.lower(), "-s", "155"]
        phones = subprocess.check_output([*cmd, "-q", "--ipa", spoken], text=True)
        print(dialect, phones)
        for sequence in (
            "lˈɪv",
            "lˈaɪv",
            "ɹˈiːd",
            "ɹˈɛd",
            "ɹˈuːtə" if dialect == "en-GB" else "ɹˈaʊɾɚ",
        ):
            if sequence not in phones:
                raise ValueError(sequence)
        path = out / f"espeak-{dialect}.wav"
        subprocess.run([*cmd, "-w", str(path), spoken], check=True)
        with wave.open(str(path), "rb") as wav:
            if wav.getnframes() < wav.getframerate() * 5:
                raise ValueError(path)


if __name__ == "__main__":
    main()
