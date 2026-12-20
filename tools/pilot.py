"""Generate eight same-voice matched stimuli and one randomized local listening pack."""

import csv
from pathlib import Path

from openpron import Resolver

from .demo import post
from .listen import prepare


def main():
    base = Path("local/pilot")
    base.mkdir(exist_ok=True, parents=True)
    with (base / "pairs.tsv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(["prompt", "reference", "candidate"])
        for i, line in enumerate(
            [
                "Bring the car keys.",
                "The car alarm rang.",
                "We had to park by the gate.",
                "I saw a star.",
            ],
            1,
        ):
            names = []
            for choice in ["retained", "linking"]:
                r = Resolver(features={"postvocalic-r": choice})
                path = base / f"{i}-{choice}.wav"
                sound = post(
                    "v1/audio/speech",
                    {
                        "input": r.render(line, format="misaki"),
                        "voice": "af_heart",
                        "model": "kokoro",
                        "response_format": "wav",
                        "stream": False,
                    },
                )
                path.write_bytes(sound)
                names.append(path.name)
            writer.writerow([f"pair-{i}", *names])
    prepare(base / "pairs.tsv", base / "panel-01")


if __name__ == "__main__":
    main()
