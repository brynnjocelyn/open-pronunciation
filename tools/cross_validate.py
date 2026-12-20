"""Out-of-fold predictions for the mapped vocabulary, grouped by exact sentence."""

import argparse
import hashlib
import json
from collections import Counter

from openpron import Resolver
from openpron.evaluate import evaluate
from openpron.model import examples, train


def fold(row):
    return int.from_bytes(hashlib.sha256(row["text"].encode()).digest(), "big") % 5


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("data")
    args = p.parse_args()
    resolver = Resolver()
    rows = [r for r in examples(args.data) if r["word"] in resolver.lexicon]
    scores = {}
    for i in range(5):
        model = train(row for row in rows if fold(row) != i)
        report = evaluate(resolver, (row for row in rows if fold(row) == i), model)
        for group, engines in report.items():
            if group == "all":
                continue
            for name, counts in engines.items():
                total = scores.setdefault(group, {}).setdefault(name, Counter())
                for k in ("correct", "wrong", "abstained", "total"):
                    total[k] += counts[k]
    print(json.dumps(scores, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
