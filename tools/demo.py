"""Optional local Kokoro-FastAPI smoke test using only the included demo text."""

import json
from pathlib import Path
from urllib.request import Request, urlopen

from openpron import Resolver


def post(path, payload):
    req = Request(
        "http://127.0.0.1:8880/" + path,
        json.dumps(payload).encode(),
        {"Content-Type": "application/json"},
    )
    with urlopen(req, timeout=90) as response:
        return response.read()


def main():
    r = Resolver()
    lines = Path("examples/demo.txt").read_text(encoding="utf-8").splitlines()
    output = []
    for line in lines:
        decisions = r.resolve(line)
        marked = r.render(line, format="misaki")
        phones = json.loads(post("dev/phonemize", {"text": marked, "language": "a"}))[
            "phonemes"
        ]
        print(marked, phones, sep="\n")
        rest = phones
        for d in decisions:
            if not d.reading or d.reading.misaki not in rest:
                raise ValueError(f"Expected phone sequence missing for {d.text}")
            rest = rest.split(d.reading.misaki, 1)[1]
        output.append(marked)
    audio = post(
        "v1/audio/speech",
        {
            "input": " ".join(output),
            "model": "kokoro",
            "voice": "af_heart",
            "response_format": "mp3",
            "stream": False,
        },
    )
    Path("demo.mp3").write_bytes(audio)


if __name__ == "__main__":
    main()
