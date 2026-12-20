"""Build a standalone field recorder from the shared prompts, with no web server."""

import argparse
import json
import re
from pathlib import Path

from openpron import load_rows

ROOT = Path(__file__).resolve().parents[1] / "listening"


def studies():
    catalog = json.loads((ROOT / "studies.json").read_text(encoding="utf-8"))
    result = {}
    ids = set()
    for key, name in catalog.items():
        if not re.fullmatch(r"[a-z-]+", key):
            raise ValueError("Invalid study name")
        prompts = list(load_rows(ROOT / f"{key}.tsv"))
        if not prompts:
            raise ValueError(f"No prompts for {name}")
        for item in prompts:
            code = item["id"]
            words = re.findall(r"[a-z]+", item["prompt"].lower())
            if (
                not re.fullmatch(r"[A-Z][0-9]{2,4}", code)
                or code in ids
                or item["target"] not in words
            ):
                raise ValueError(f"Check identifier and target for {name} {code}")
            ids.add(code)
        result[key] = {"name": name, "prompts": prompts}
    return result


def build():
    template = (ROOT / "template.html").read_text(encoding="utf-8")
    return template.replace(
        '"STUDIES_PLACEHOLDER"', json.dumps(studies()).replace("<", "\\u003c")
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "path", nargs="?", type=Path, default=Path("dist/recorder.html")
    )
    args = parser.parse_args()
    args.path.parent.mkdir(exist_ok=True, parents=True)
    args.path.write_text(build(), encoding="utf-8")
