"""A small reproducible per-word averaged perceptron. No model downloads."""

import json
from collections import Counter, defaultdict
from pathlib import Path
from random import Random

from . import normalize, tokens


def features(text, start, end, previous="", following=""):
    left = tokens(text[:start])[-12:]
    right = tokens(text[end:])[:12]
    out = ["bias", "case=" + str(text[start].isupper())]
    for side, seq in [("L", left[::-1]), ("R", right)]:
        seq = seq + ["<end>"]
        for i, w in enumerate(seq[:3]):
            out.append(f"{side}{i}={w}")
            if len(w) > 3:
                out.append(f"{side}{i}~{w[-3:]}")
        out.append(side + "pair=" + " ".join(seq[:2]))
    out.extend("near=" + w for w in sorted(set(left + right)))
    out.extend(
        "context=" + w for w in sorted(set(tokens(previous) + tokens(following)))
    )
    return out


def inputs(row):
    return {
        k: row[k] for k in ("text", "start", "end", "previous", "following") if k in row
    }


def examples(path):
    with Path(path).open(encoding="utf-8") as f:
        for line in f:
            row = json.loads(line)
            a, b = row["start"], row["end"]
            if (
                not 0 <= a < b <= len(row["text"])
                or normalize(row["text"][a:b]) != row["word"]
            ):
                raise ValueError(f"Bad target at {a}:{b}")
            yield row


def train(rows, epochs=8):
    groups = defaultdict(list)
    for row in rows:
        if row["sense"] is not None:
            groups[row["word"]].append((features(**inputs(row)), row["sense"]))
    model = {}
    for word, items in sorted(groups.items()):
        counts = Counter(y for _, y in items)
        labels = sorted(counts, key=lambda y: (-counts[y], y))
        weights, totals, last = Counter(), Counter(), Counter()
        rng = Random(42)
        step = 0
        for _ in range(epochs):
            rng.shuffle(items)
            for xs, gold in items:
                pred = max(labels, key=lambda y: sum(weights[y, x] for x in xs))
                if pred != gold:
                    for y, delta in [(gold, 1), (pred, -1)]:
                        for x in xs:
                            k = (y, x)
                            totals[k] += (step - last[k]) * weights[k]
                            last[k] = step
                            weights[k] += delta
                step += 1
        model[word] = {y: {} for y in labels}
        for (y, x), v in weights.items():
            avg = (totals[y, x] + (step - last[y, x]) * v) / step
            if avg:
                model[word][y][x] = round(avg, 6)
    return model


def predict(model, text, start, end, **context):
    weights = model.get(normalize(text[start:end]))
    if not weights:
        return None
    xs = features(text, start, end, **context)
    return max(weights, key=lambda y: sum(weights[y].get(x, 0) for x in xs))
