"""Split training data by exact sentence for rule discovery."""

import argparse
import hashlib
import json
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("directory", type=Path)
    args = p.parse_args()
    args.directory.mkdir(parents=True, exist_ok=False)
    with (
        (args.directory / "mine.jsonl").open("x", encoding="utf-8") as train,
        (args.directory / "dev.jsonl").open("x", encoding="utf-8") as dev,
        args.source.open(encoding="utf-8") as f,
    ):
        for line in f:
            text = json.loads(line)["text"]
            split = hashlib.sha256(text.encode()).digest()[0]
            print(line.rstrip("\n"), file=dev if split < 64 else train)


if __name__ == "__main__":
    main()
