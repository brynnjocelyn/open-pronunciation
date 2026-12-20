"""Convert a separate checkout of WikipediaHomographData into target spans."""

import argparse
import csv
import json
from pathlib import Path

# Upstream word IDs in the same order as these local sense names.
MAP = {
    "read_past": "past",
    "read_present": "base",
    "live_adj": "active",
    "live_vrb": "reside",
    "lead_nou": "metal",
    "lead_nou-vrb": "guide",
    "wind_nou": "air",
    "wind_vrb": "turn",
    "bass": "music",
    "bass_corp": "fish",
    "bow_nou-knot": "arch",
    "bow_nou-ship": "bend",
    "tear_nou": "eye",
    "tear_vrb": "rip",
    "wound_nou-vrb": "injury",
    "wound_vrb": "wrapped",
    "minute": "time",
    "minute_adj": "tiny",
    "dove": "bird",
    "dove_vrb": "dived",
    "close_adj-nou": "near",
    "close_vrb": "shut",
    "refuse_nou": "waste",
    "refuse_vrb": "decline",
    "content_adj-nou-vrb": "satisfied",
    "content_nou": "material",
    "separate_adj": "apart",
    "separate_vrb": "divide",
    "present_adj-nou": "noun",
    "present_vrb": "verb",
}
for w in (
    "record",
    "reject",
    "object",
    "project",
    "use",
    "import",
    "export",
    "permit",
    "attribute",
    "console",
    "contract",
):
    MAP[w + "_nou"] = "noun"
    MAP[w + "_vrb"] = "verb"


def convert(row):
    t = row["sentence"]
    raw = t.encode()
    a, b = (len(raw[: int(row[key])].decode()) for key in ("start", "end"))
    w = row["homograph"].lower()
    if not 0 <= a < b <= len(t) or t[a:b].lower() != w:
        raise ValueError(f"Invalid upstream span for {w}")
    label = row["wordid"]
    return {"word": w, "text": t, "start": a, "end": b, "sense": MAP.get(label, label)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("split", choices=["train", "eval"])
    args = parser.parse_args()
    files = sorted((args.repo / "data" / args.split).glob("*.tsv"))
    if not files:
        parser.error("No source files")
    for path in files:
        with path.open(encoding="utf-8", newline="") as f:
            for item in csv.DictReader(f, dialect="excel-tab"):
                print(json.dumps(convert(item), ensure_ascii=False))
