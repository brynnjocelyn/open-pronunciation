# Reproduce the results

Run from a fresh checkout with Python 3.14.10 for the reference run. The library supports Python 3.10 or newer.

```sh
mkdir -p local
python3 -m unittest discover -s tests -v
python3 -m openpron train corpus/train.jsonl > local/context.json
python3 -m openpron improve corpus/train.jsonl corpus/dev.jsonl local/candidate.tsv --protect examples/contrast.jsonl --model local/context.json
python3 -m openpron evaluate corpus/test.jsonl --rules local/candidate.tsv --model local/context.json --by-word
```

The learner mines a token to the left or right of a target.
A cue must have a consistent reading in at least four different training sentences.
The learner tests each candidate on held-out development examples and the regression suite.
It requires two distinct validation improvements and rejects new mistakes or lost correct answers.
It reloads the candidate file and repeats the checks. The optional model adds a second check with fallback enabled.
The output path must be new. Load it explicitly with `--rules`. The base rules remain unchanged.
The included demonstration learns “live session” from five examples and resolves two unanswered validation cases.
The protected suite contains 93 examples. These checks cannot prevent errors on other phrases.

## Larger model

The optional [WikipediaHomographData](https://github.com/google-research-datasets/WikipediaHomographData) checkout supplies additional isolated sentences.
The importer converts UTF-8 byte offsets to Unicode character offsets.

```sh
git clone https://github.com/google-research-datasets/WikipediaHomographData.git local/wiki
git -C local/wiki checkout 8f008f021e88f8b71118a27ae655f1f3121162bc
python3 -m tools.wiki local/wiki train > local/wiki-train.jsonl
python3 -m tools.wiki local/wiki eval > local/wiki-eval.jsonl
cat corpus/train.jsonl local/wiki-train.jsonl > local/combined-train.jsonl
python3 -m openpron train local/combined-train.jsonl > local/combined.json
python3 -m openpron evaluate corpus/test.jsonl --rules local/candidate.tsv --model local/combined.json --by-word
python3 -m openpron evaluate local/wiki-eval.jsonl --rules local/candidate.tsv --model local/combined.json --by-word
```

The trainer uses eight passes and random seed 42. It uses nearby tokens, suffixes, case, token pairs and adjacent text.
The model skips null labels. Preserve row order to reproduce the weights.

## Label results

Each fraction counts correct answers over all targets. The rule column also counts abstentions in its denominator.

| Data and model | Most frequent | Rules | Classifier alone | Rules with fallback |
| --- | ---: | ---: | ---: | ---: |
| [Original test, context model](reports/context.json) | 42/75 | 71/75 | 51/75 | 73/75 |
| [Original test, combined model](reports/combined.json) | 42/75 | 71/75 | 58/75 | 74/75 |
| [Wikipedia, mapped words only](reports/wiki.json) | 201/260 | 99/260 | 229/260 | 238/260 |

The candidate rules abstained four times on the original test and 160 times on the mapped Wikipedia set.
The combined model misread “bow” in “She tied a blue bow.” on the original test.
The project examples are synthetic. Earlier error analysis used the Wikipedia evaluation set to revise grammar rules.
Treat these as development results. The evaluation measures sense labels. It cannot establish acoustic accuracy or local naturalness.
See the [listening protocol](listening/README.md) for those questions.
