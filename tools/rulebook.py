"""Print the human-readable view of the shared TSV tables."""

from openpron import DATA, Resolver, load_rows
from openpron.learn import target
from openpron.model import examples


def rule_examples(resolver):
    """Take only examples where the named rule won with the expected reading."""
    witnesses = {}
    for line, row in enumerate(examples("examples/contrast.jsonl"), 1):
        decision = target(resolver, row)
        if (
            not decision
            or not decision.reading
            or decision.reading.sense != row["sense"]
        ):
            continue
        a, b, t = row["start"], row["end"], row["text"]
        marked = t[:a] + "**" + t[a:b] + "**" + t[b:]
        passage = " ".join(
            part for part in (row.get("previous"), marked, row.get("following")) if part
        )
        for key in decision.evidence:
            witnesses.setdefault(key, (line, passage))
    return witnesses


def main():
    us = Resolver()
    gb = Resolver(dialect="en-GB")
    witnesses = rule_examples(us)
    print("""# English pronunciation rules

[Edit the rules](openpron/rules.tsv) or [add a contrast example](CONTRIBUTING.md).
Run `python3 -m tools.rulebook > RULEBOOK.md` to refresh this view.

Each rule selects a meaning. The dialect selects its sounds.
Read a space as a choice between patterns. An underscore connects consecutive tokens.
The symbol `@` marks the word under consideration. A dollar sign refers to a token group.

A frame takes priority over a neighboring token. A neighboring token takes priority over a clause cue.
A cue from the previous or following sentence has the lowest priority.
The resolver leaves tied readings open. A single dictionary reading needs no context.

Each example links to a regression test. Bold type marks its target.

## Token groups
""")
    for row in load_rows(DATA / "classes.tsv"):
        print(f"- `${row['name']}` includes {row['members']}.")
    index = {}
    for rule in load_rows(DATA / "rules.tsv"):
        word, sense, _ = rule["id"].split(".")
        index.setdefault((word, sense), []).append(rule)
    for word, entries in sorted(us.lexicon.items()):
        print(f"\n## {word}")
        for sense, entry in entries.items():
            print(
                f"\n**{entry.gloss.capitalize()}** (`{sense}`) · US /{entry.ipa}/ · GB /{gb.lexicon[word][sense].ipa}/\n"
            )
            for rule in index.get((word, sense), []):
                line, passage = witnesses[rule["id"]]
                print(f"- {passage} [Test](examples/contrast.jsonl#L{line})<br>")
                print(f"  {rule['scope']} · `{rule['cues']}` · `{rule['id']}`")


if __name__ == "__main__":
    main()
