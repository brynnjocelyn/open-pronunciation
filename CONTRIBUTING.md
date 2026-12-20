# Contributing pronunciations

Start with two original example sentences that require different readings. Include a case where the rule must abstain.
Keep personal logs, transcripts, and private names out of examples and model weights.
Use only data you have permission to share. Document its source, accent, and review status.

## File formats

All text files use UTF-8. The tables use tabs and one header row.

- [en-US.tsv](openpron/en-US.tsv) identifies a reading by word and stable sense ID.
  Each row gives a gloss, broad IPA, stressed ARPAbet and an optional Misaki spelling.
  A custom dictionary can omit the entire Misaki column.
- [classes.tsv](openpron/classes.tsv) lists reusable sets of alternative tokens.
- [rules.tsv](openpron/rules.tsv) gives each rule an ID of the form `word.sense.name`, one scope, and a list of cues.
  Spaces separate alternatives. Underscores join consecutive tokens. A dollar sign selects a word class.
  For example, `$be_$adverb` matches “was never” or “are often”.
- [contrast.jsonl](examples/contrast.jsonl) holds one labeled target per line.
  `text[start:end]` selects the word using zero-based Unicode code points. The end is exclusive.
  `previous` and `following` are optional text fields outside those offsets. A null sense means the rules should abstain.

| Priority | Scope | Cue meaning |
| --- | --- | --- |
| 4 | frame | Match a sequence with the target at `@`, such as `has_@_access`. |
| 3 | left, right | Match immediately before or after the target. |
| 2 | clause | Look on either side within 12 tokens. Stop at clause punctuation. |
| 1 | adjacent | Search the preceding and following sentences. |

The highest matching priority wins. A tie across senses returns `conflict`. No match returns `unknown` unless a model supplies a mapped label.
The tokenizer folds case, normalizes curly apostrophes and splits hyphens into tokens. It retains original offsets.
Sentence boundaries use line breaks or whitespace after a period, question mark, or exclamation mark.
Abbreviations and quoted sentences can cause incorrect boundaries. Use explicit context for segmented input.

## Check a change

```sh
python3 -m unittest discover -s tests -v
python3 -m openpron evaluate examples/contrast.jsonl --by-word
```

Report coverage, errors, and changes to competing readings. Include evidence for regional or disputed pronunciations.
Do not tune on the final test set. Treat a test set as development data once you use its errors to revise rules.
The supplied examples test specific behaviors. They cannot measure accuracy on unseen documents.

## Pronunciation profiles

Add a spelling and sense to the base table before adding rules.
Add any British changes to [en-GB.tsv](openpron/en-GB.tsv). Unchanged entries inherit the base IPA and Misaki values.
Add both engine spellings to [espeak.tsv](openpron/espeak.tsv). Use US ARPAbet only with the US profile.
Edit [regional.tsv](openpron/regional.tsv) to add a feature choice. Supply matching word lists for all alternatives.
Include a short comparison phrase, a source, limitations and counterexamples.
Avoid labeling every person in a region with the same feature.

Run `python3 -m tools.rulebook > RULEBOOK.md` to refresh the readable rules.
Add original examples in [the corpus format](corpus/README.md).
Keep development and training target sentences separate. Reserve the test set for reporting.
Keep all new private recordings, ratings and answer keys under `local/`.

## Minimum evidence for a rule

1. Add a labeled sentence where the rule selects the expected sound. The example must trigger the rule at the winning priority.
2. Add a competing reading. Include an ambiguous example when context may not be enough.
3. Run `python3 -m tools.rulebook > RULEBOOK.md`. The generated entry links to the protected example.
4. Regenerate the candidate rule file, weights and reports using [the benchmark commands](BENCHMARK.md) when their inputs change.
5. Run `python3 -m unittest discover -s tests -v`. Report errors fixed and correct readings lost, by word.

For audio sources, record the publisher, original URL, license evidence, time range and any edits.
Keep catalog leads separate from material cleared for training. A public URL alone cannot establish permission or regional origin.
Do not post private voice recordings, consent forms, speaker identifiers or listening keys.
