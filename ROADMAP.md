# Open Pronunciation roadmap

The project helps voice builders choose sounds from text and test those choices with local listeners.
Contributors can work on language rules, regional speech or recording quality independently.

## Current work

| Area | Available today | Next check |
| --- | --- | --- |
| English rules | [126 rules with examples](RULEBOOK.md) and 157 protected cases | Add a competing reading and a case where the system should defer for each new pattern. |
| Training data | [367 original examples](corpus/README.md) including 29 pairs with changing context | Obtain independent labels for complete passages. Keep each document in one split. |
| Regional research | [Six prompt sets](listening/README.md) with 80 prompts | Review terms and reading conditions with speakers from each community. |
| Audio collection | A local recorder, WAV checks and a blind comparison tool | Run separate recording and listening pilots. Report missing prompts and discarded clips. |
| Learning | A candidate rule generator and [per-word scores](BENCHMARK.md) | Track both correct answers lost and errors fixed. Review regressions before promotion. |
| Integrations | US and British mappings, Kokoro, eSpeak NG, SSML and US ARPAbet | Test stress placement, unsupported phones and sentence boundaries with an additional engine. |

## First community milestone

1. Collect two readings per prompt from consenting adults. Record the scope of permission separately.
2. Hold out entire speakers and documents. Give each evaluator a fresh randomized listening pack.
3. Measure label correctness, how often rules answer, naturalness and local familiarity separately.
4. Report variation between speakers. Retain failed comparisons so a later change can address them.
5. Release only material approved for publication. Keep unreviewed recordings outside the repository.

The historical index locates recordings. It does not establish a speaker's language background.
The first studies focus on specific pronunciation patterns. An individual can use several patterns associated with different places.

## Long-term targets

Our working targets are 2,500 documented rules, 50,000 original examples, 12 regional studies and five tested voice engines.
We aim for 98% correct labels on an independent benchmark and 4.5 out of 5 for regional naturalness.
No independent panel has measured these targets. Counts alone do not demonstrate accuracy.

## How to help

Read [the contribution guide](CONTRIBUTING.md). Start with a word whose meaning changes between two sentences.
For regional work, describe which sounds differ and where you hear them. Avoid personal details or recordings in public issues.
Use the [benchmark instructions](BENCHMARK.md) to report the effect on other readings.
