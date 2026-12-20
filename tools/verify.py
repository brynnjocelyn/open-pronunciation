"""Reproduce checked-in reports without modifying the project."""

import argparse
import csv
import json
import subprocess
import sys
from pathlib import Path

from openpron import Resolver
from openpron.evaluate import evaluate
from openpron.model import examples, train

from .wiki import convert


def wiki_rows(repo, split):
    for file in sorted((repo / "data" / split).glob("*.tsv")):
        with file.open(encoding="utf-8", newline="") as stream:
            for row in csv.DictReader(stream, dialect="excel-tab"):
                yield convert(row)


def verify_wiki(repo):
    rows = list(examples("corpus/train.jsonl"))
    rows.extend(wiki_rows(repo, "train"))
    weights = train(rows)
    if weights != json.loads(Path("models/combined.json").read_text(encoding="utf-8")):
        raise ValueError(
            "Combined weights differ. Check the corpus revision and row order."
        )
    report = evaluate(
        Resolver(rules="models/candidate.tsv"), wiki_rows(repo, "eval"), weights
    )
    if report != json.loads(Path("reports/wiki.json").read_text(encoding="utf-8")):
        raise ValueError("Wikipedia evaluation differs from the published report")
    print("Combined weights and Wikipedia evaluation reproduced.")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--wiki", type=Path)
    args = p.parse_args()
    subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests"], check=True
    )
    if args.wiki:
        verify_wiki(args.wiki)
