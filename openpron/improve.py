"""Discover errors on labeled development data and generate an audited rule book."""

from copy import copy
from pathlib import Path

from . import Resolver
from .learn import propose, target
from .model import examples


def inspect_rows(resolver, rows):
    results = []
    for i, row in enumerate(rows):
        hit = target(resolver, row)
        if not hit or (row["sense"] is not None and row["sense"] not in hit.candidates):
            raise ValueError(f"Unmapped target or label at row {i + 1}")
        guess = hit.reading.sense if hit.reading else None
        results.append(
            {
                "id": row.get("id", i + 1),
                "word": row["word"],
                "expected": row["sense"],
                "actual": guess,
                "source": hit.reason,
                "rules": list(hit.evidence),
            }
        )
    return results


def check_changes(before, after):
    changes = []
    for old, new in zip(before, after, strict=True):
        if old["actual"] == new["actual"]:
            continue
        if new["actual"] != new["expected"] or new["actual"] is None:
            raise ValueError(f"Unsafe change at {new['id']}")
        changes.append({**new, "was": old["actual"]})
    return changes


def improve(train_path, dev_path, protect_path, base_path, output, model=None):
    train, dev, protected = (
        list(examples(p)) for p in (train_path, dev_path, protect_path)
    )
    if not all([train, dev, protected]):
        raise ValueError(
            "Training, validation and protection sets must contain examples"
        )
    base = Resolver(rules=base_path)
    inspect_rows(base, train)
    before = inspect_rows(base, dev)
    known = inspect_rows(base, protected)
    additions = list(propose(base, train, dev, protect=protected))
    rules = Path(base_path).read_text(encoding="utf-8").rstrip() + "\n"
    for key, scope, cue, _, _ in additions:
        rules += f"{key}\t{scope}\t{cue}\n"
    # Reload the serialized file, so checks include parsing and rule interactions.
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "candidate.tsv"
        path.write_text(rules, encoding="utf-8")
        candidate = Resolver(rules=path)
    after = inspect_rows(candidate, dev)
    changes = check_changes(before, after)
    check_changes(known, inspect_rows(candidate, protected))
    if model:
        old, new = copy(base), copy(candidate)
        old.model = new.model = model
        for rows in [dev, protected]:
            check_changes(inspect_rows(old, rows), inspect_rows(new, rows))
    with Path(output).open("x", encoding="utf-8") as dest:
        dest.write(rules)
    return {
        "validation": len(dev),
        "protected": len(known),
        "model_checked": bool(model),
        "errors_before": [row for row in before if row["actual"] != row["expected"]],
        "changes": changes,
        "remaining": [row for row in after if row["actual"] != row["expected"]],
        "rules_added": [
            {"id": key, "support": n, "gains": g} for key, _, _, n, g in additions
        ],
    }
