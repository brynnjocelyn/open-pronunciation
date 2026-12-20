"""Download an indexed subset of historical Citizen DJ samples for local listening."""

import argparse
import csv
import hashlib
import re
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import Request, urlopen

CATALOG = "https://citizen-dj.labs.loc.gov/loc-american-english-dialect-recordings/use/"
# Catalog locations describe recording items. They are not inferred speaker labels.
ITEMS = {
    "AR": [231, 232, 233, 235, 31, 30],
    "CO": [66, 67, 68, 69, 70, 72, 73, 74, 75],
    "KY": [355, 356, 357, 358],
    "MA": [76, 77, 78, 79, 80],
    "MI": [120, 121, 122, 123, 85],
    "MN": [164, 306, 161, 162, 307, 157, 158, 305],
    "NY": [56],
    "SC": [15, 16],
    "TX": [28],
    "VA": [226, 227, 223],
    "WV": [63, 61, 65, 60, 62, 64],
}


def catalog():
    with urlopen(
        Request(
            CATALOG,
            headers={
                "User-Agent": "OpenPron/0.2 (+https://github.com/brynnjocelyn/open-pronunciation)"
            },
        ),
        timeout=30,
    ) as resp:
        html = resp.read().decode()
    selected = {f"afccal{i:06d}": region for region, ids in ITEMS.items() for i in ids}
    pattern = r'href="(https://s3\.amazonaws\.com/citizen-dj-assets\.labs\.loc\.gov/audio/samplepacks/loc-american-english-dialect-recordings/[^"/]+?_(afccal\d{6})_(\d{3})_[\d-]+\.wav)"'
    items = [
        (f"{key}-{seq}", selected[key], key, url)
        for url, key, seq in re.findall(pattern, html)
        if key in selected
    ]
    if {entry[2] for entry in items} != set(selected):
        raise ValueError("Check catalog availability and item identifiers")
    return sorted(items)


def fetch(folder, entry):
    code, state, key, url = entry
    path = folder / f"{code}.wav"
    if not path.exists():
        for i in range(3):
            try:
                with urlopen(url, timeout=45) as response:
                    audio = response.read()
                if not audio.startswith(b"RIFF"):
                    raise ValueError(f"Expected WAV for {code}")
                path.write_bytes(audio)
                break
            except OSError:
                if i == 2:
                    raise
    with wave.open(str(path), "rb") as wav:
        seconds = round(wav.getnframes() / wav.getframerate(), 3)
        if seconds <= 0:
            raise ValueError(code)
    return (
        code,
        state,
        key,
        seconds,
        hashlib.sha256(path.read_bytes()).hexdigest(),
        f"https://www.loc.gov/item/{key}/",
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    args.directory.mkdir(exist_ok=True, parents=True)
    items = catalog()
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(lambda item: fetch(args.directory, item), items))
    with (args.directory / "index.tsv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(
            ["clip", "catalog_state", "item", "seconds", "sha256", "source"]
        )
        writer.writerows(rows)
    print(
        len(rows),
        "clips from",
        len({r[2] for r in rows}),
        "items in",
        len({r[1] for r in rows}),
        "states",
        round(sum(r[3] for r in rows), 1),
        "seconds",
    )


if __name__ == "__main__":
    main()
