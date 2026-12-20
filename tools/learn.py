"""Generate a separate candidate rule book. Never use the evaluation split here."""

import argparse
from pathlib import Path

from openpron import DATA, Resolver
from openpron.learn import propose
from openpron.model import examples


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("train")
    p.add_argument("dev")
    p.add_argument("output", type=Path)
    p.add_argument("--protect", default="examples/contrast.jsonl")
    args = p.parse_args()
    accepted = list(
        propose(
            Resolver(),
            examples(args.train),
            examples(args.dev),
            protect=examples(args.protect),
        )
    )
    with args.output.open("x", encoding="utf-8") as f:
        f.write((DATA / "rules.tsv").read_text(encoding="utf-8"))
        for name, scope, cue, support, gains in accepted:
            print(f"{name} supported by {support} sentences, improved {gains}")
            print(name, scope, cue, sep="\t", file=f)
    print(f"Added {len(accepted)} rules to {args.output}")


if __name__ == "__main__":
    main()
