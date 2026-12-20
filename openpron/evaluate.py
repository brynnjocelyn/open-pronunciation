"""Compare rule coverage, wrong overrides and fallback choices on labeled spans."""

from collections import Counter, defaultdict
from copy import copy

from .learn import target as find_target
from .model import inputs, predict


def evaluate(resolver, rows, model=None):
    counts = defaultdict(Counter)
    runtime = copy(resolver)
    runtime.model = model
    for row in rows:
        target = row["word"]
        gold = row["sense"]
        in_book = target in resolver.lexicon
        hit = None
        if in_book:
            if gold is not None and gold not in resolver.lexicon[target]:
                raise ValueError(f"Unmapped sense {target}.{gold}")
            hit = find_target(resolver, row)
        rule = hit.reading.sense if hit and hit.reading else None
        guesses = {"rules": rule}
        if model:
            best = next(iter(model.get(target, {})), None)
            predicted = predict(model, **inputs(row))
            # Use the real runtime for mapped words, including conflict abstentions.
            combined = predicted
            if in_book:
                selected = find_target(runtime, row)
                combined = (
                    selected.reading.sense if selected and selected.reading else None
                )
            guesses.update(majority=best, model=predicted, combined=combined)
        for scope in ["all", "dictionary", target] if in_book else ["all"]:
            for engine, guess in guesses.items():
                if gold is None:
                    key = "withheld" if guess is None else "overrides"
                else:
                    key = (
                        "abstained"
                        if guess is None
                        else ("correct" if guess == gold else "wrong")
                    )
                counts[scope, engine][key] += 1
    report = {}
    for (scope, engine), c in counts.items():
        total = c["correct"] + c["wrong"] + c["abstained"]
        n = total - c["abstained"]
        report.setdefault(scope, {})[engine] = {
            "total": total,
            "correct": c["correct"],
            "wrong": c["wrong"],
            "abstained": c["abstained"],
            "accuracy_when_answered": round(c["correct"] / n, 4) if n else None,
            "coverage": round(n / total, 4) if total else None,
        }
        if c["withheld"] + c["overrides"]:
            report[scope][engine].update(
                ambiguous_withheld=c["withheld"], ambiguous_overridden=c["overrides"]
            )
    return report
