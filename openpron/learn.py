"""Mine one-token rules, then keep only changes supported by separate examples."""

from collections import Counter, defaultdict
from copy import deepcopy

from . import Rule, tokens


def target(resolver, row):
    return next(
        (
            d
            for d in resolver.resolve(
                row["text"],
                previous=row.get("previous", ""),
                following=row.get("following", ""),
            )
            if (d.start, d.end) == (row["start"], row["end"])
        ),
        None,
    )


def propose(resolver, train, dev, min_train=4, min_dev=2, *, protect=()):
    """Return accepted extensions in replay order. Never mutate the installed rules."""
    train = list(train)
    dev = list(dev)
    if {r["text"] for r in train} & {r["text"] for r in dev}:
        raise ValueError("Use different sentences for mining and validation")
    protect = list(protect)
    work = deepcopy(resolver)
    counts = defaultdict(Counter)
    seen = set()
    for row in train:
        word = row["word"]
        if word not in work.lexicon:
            continue
        text = row["text"]
        for scope, seq in [
            ("left", tokens(text[: row["start"]])[-1:]),
            ("right", tokens(text[row["end"] :])[:1]),
        ]:
            if not seq or not seq[0].isalpha():
                continue
            key = (word, scope, seq[0])
            if (text, key, row["sense"]) not in seen:
                counts[key][row["sense"]] += 1
                seen.add((text, key, row["sense"]))
    for (word, scope, cue), c in sorted(counts.items()):
        if len(c) != 1:
            continue
        sense, n = c.most_common(1)[0]
        if sense not in work.lexicon[word] or n < min_train:
            continue
        name = f"{word}.{sense}.learned-{scope}-{cue}"
        if any(r.id == name for r in work.rules[word]):
            continue
        rows = [r for r in dev if r["word"] == word]
        validation_count = len(rows)
        rows.extend(r for r in protect if r["word"] == word)
        before = [target(work, r) for r in rows]
        work.rules[word].append(Rule(name, scope, ((cue,),)))
        gains = set()
        for idx, (row, old) in enumerate(zip(rows, before)):
            new = target(work, row)
            prior = old.reading.sense if old and old.reading else None
            after = new.reading.sense if new and new.reading else None
            if prior == after:
                continue
            if after is None or after != row["sense"]:
                work.rules[word].pop()
                break
            if idx < validation_count:
                gains.add(row["text"])
        else:
            if len(gains) < min_dev:
                work.rules[word].pop()
            else:
                yield name, scope, cue, n, len(gains)
