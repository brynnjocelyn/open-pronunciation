"""Compare US pronunciation choices with the same local Kokoro voice."""

import json
from pathlib import Path

from openpron import Resolver

from .demo import post


def main():
    lines = []
    for feature, choices, text in [
        ("pin-pen", ["distinct", "merged"], "A pin and a pen. Ten and tin."),
        ("cot-caught", ["distinct", "merged"], "Cot and caught. Stock and stalk."),
        (
            "postvocalic-r",
            ["retained", "linking"],
            "Park the car. The car alarm is loud.",
        ),
        ("aunt", ["ant", "ahnt"], "My aunt is here."),
    ]:
        for choice in choices:
            r = Resolver(features={feature: choice})
            marked = r.render(text, format="misaki")
            phones = json.loads(
                post("dev/phonemize", {"language": "a", "text": marked})
            )["phonemes"]
            print(feature, choice, phones)
            rest = phones
            for d in r.resolve(text):
                if d.reading.misaki not in rest:
                    raise ValueError((d, phones))
                rest = rest.split(d.reading.misaki, 1)[1]
            lines.append(marked)
    sound = post(
        "v1/audio/speech",
        {
            "input": " ".join(lines),
            "model": "kokoro",
            "voice": "af_heart",
            "response_format": "mp3",
            "stream": False,
        },
    )
    Path("dist").mkdir(exist_ok=True)
    Path("dist/regional-choices.mp3").write_bytes(sound)


if __name__ == "__main__":
    main()
