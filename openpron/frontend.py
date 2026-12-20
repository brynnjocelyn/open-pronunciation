"""Word-aligned ARPAbet for downstream speech models."""

import re
from collections import defaultdict
from pathlib import Path

from . import TOKEN, normalize


def load_cmu(path):
    words = defaultdict(list)
    with Path(path).open(encoding="utf-8") as f:
        for line in f:
            if line.startswith(";;;"):
                continue
            fields = line.partition("#")[0].split()
            if len(fields) < 2:
                continue
            word = re.sub(r"\(\d+\)$", "", fields[0].lower())
            words[word].append(" ".join(fields[1:]))
    return dict(words)


def align(resolver, lexicon, text, **context):
    """Keep punctuation, unknown words, and unresolved senses visible to the caller."""
    if resolver.dialect != "en-US":
        raise ValueError("CMUdict supplies US English only")
    decisions = {d.start: d for d in resolver.resolve(text, **context)}
    for m in TOKEN.finditer(text):
        word = normalize(m.group())
        d = decisions.get(m.start())
        phones = None
        choices = lexicon.get(word, [])
        if d:
            source = d.reason
            choices = [r.arpabet for r in resolver.lexicon[word].values()]
            if d.reading:
                phones = d.reading.arpabet
        elif choices:
            source = "cmudict"
            phones = choices[0]
        else:
            source = "oov" if any(c.isalnum() for c in word) else "punctuation"
        yield {
            "text": m.group(),
            "start": m.start(),
            "end": m.end(),
            "source": source,
            "arpabet": phones,
            "variants": choices,
        }
