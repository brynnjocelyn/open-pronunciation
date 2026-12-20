"""Create randomized A/B packs and summarize completed anonymous ratings."""

import argparse
import csv
import secrets
import shutil
import statistics
from collections import defaultdict
from pathlib import Path

FIELDS = ["trial", "natural_a", "natural_b", "local_a", "local_b"]


def prepare(source, output):
    # Input names may identify a voice or condition. Only expose random trial labels.
    with Path(source).open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    if not rows:
        raise ValueError("Expected at least one comparison")
    root = Path(source).parent
    output = Path(output)
    output.mkdir(parents=True, exist_ok=False)
    public = output / "listener"
    public.mkdir()
    rng = secrets.SystemRandom()
    rng.shuffle(rows)
    with (
        (public / "ratings.tsv").open("w", encoding="utf-8", newline="") as rf,
        (output / "key.tsv").open("w", encoding="utf-8", newline="") as kf,
    ):
        scores = csv.writer(rf, delimiter="\t", lineterminator="\n")
        key = csv.writer(kf, delimiter="\t", lineterminator="\n")
        scores.writerow(FIELDS)
        key.writerow(["trial", "prompt", "candidate"])
        for row in rows:
            trial = secrets.token_hex(6)
            order = ["reference", "candidate"]
            rng.shuffle(order)
            settings = None
            for side, label in zip("ab", order):
                path = root / row[label]
                if path.suffix.lower() != ".wav":
                    raise ValueError("Use PCM WAV for both conditions")
                # Re-encode only PCM frames to strip source names and metadata.
                import wave

                with (
                    wave.open(str(path), "rb") as src,
                    wave.open(str(public / f"{trial}-{side}.wav"), "wb") as dst,
                ):
                    # Streaming WAV headers can have an unknown 0xffffffff length.
                    params = src.getparams()[:3]
                    dst.setparams((*params, 0, "NONE", "not compressed"))
                    if settings and settings != params:
                        raise ValueError("Audio settings differ within pair")
                    settings = params
                    while frames := src.readframes(65536):
                        dst.writeframesraw(frames)
                    if not dst.getnframes():
                        raise ValueError(f"Empty recording {path}")
            scores.writerow([trial, "", "", "", ""])
            key.writerow([trial, row["prompt"], "ab"[order.index("candidate")]])
    shutil.copyfile(
        Path(__file__).resolve().parents[1] / "listening/listener.md",
        public / "README.md",
    )


def records(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def summarize(packs):
    deltas = defaultdict(list)
    seen = set()
    for pack in packs:
        key = {row["trial"]: row for row in records(Path(pack) / "key.tsv")}
        ratings = records(Path(pack) / "listener/ratings.tsv")
        if (
            len(ratings) != len(key)
            or {row["trial"] for row in ratings} != set(key)
            or seen.intersection(key)
        ):
            raise ValueError("Duplicate or mismatched trials")
        seen.update(key)
        listener = defaultdict(list)
        for row in ratings:
            condition = key[row["trial"]]["candidate"]
            if condition not in ("a", "b"):
                raise ValueError("Bad answer key")
            for dimension in ["natural", "local"]:
                a, b = [row[f"{dimension}_{side}"].strip() for side in "ab"]
                if not a and not b:
                    continue
                if a not in ("1", "2", "3", "4", "5") or b not in (
                    "1",
                    "2",
                    "3",
                    "4",
                    "5",
                ):
                    raise ValueError("Rate both sides from 1 to 5 or skip both")
                listener[dimension].append(
                    (int(a) - int(b)) * (1 if condition == "a" else -1)
                )
        for dimension, scores in listener.items():
            deltas[dimension].append(statistics.mean(scores))
    return {
        dim: {
            "listeners": len(vals),
            "mean_paired_difference": round(statistics.mean(vals), 3),
        }
        for dim, vals in deltas.items()
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    make = commands.add_parser("prepare")
    make.add_argument("source")
    make.add_argument("directory")
    score = commands.add_parser("score")
    score.add_argument("packs", nargs="+")
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.source, args.directory)
    else:
        print(summarize(args.packs))
