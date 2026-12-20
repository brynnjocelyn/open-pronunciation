# Open Pronunciation

An offline English pronunciation library for speech systems. Give it a passage and a speaker profile.
It chooses a meaning for each supported word and supplies the sounds for that reading.
It also reports which rules fired and where the evidence conflicts.

[Read the rule book](RULEBOOK.md) · [Explore the corpus](corpus/README.md) · [Download model weights](models/README.md) · [Run the benchmarks](BENCHMARK.md) · [Test regional speech](listening/README.md)

[Roadmap](ROADMAP.md) · [Download the offline recorder](https://github.com/brynnjocelyn/open-pronunciation/releases/download/v0.2.0a2/recorder.html) · [Recording instructions](listening/README.md#record-locally)

## Hear the difference

Use Python 3.10 or later. The library has no runtime dependencies and makes no network requests.
Run the following commands from the source directory.

```sh
python3 -m openpron resolve 'I read the paper.' --previous 'This is my routine every morning.'
python3 -m openpron resolve 'I read the paper.' --previous 'This happened yesterday.'
python3 -m openpron resolve 'Park the car. The car alarm rang.' --profile examples/linking-r.json
```

The first two commands give /ɹiːd/ and /ɹɛd/. In isolation, the rules leave “I read the paper” open.
The third command drops final R before a pause and restores it before the vowel in “alarm”.

```python
from openpron import Resolver

r = Resolver(dialect="en-GB")
text = "Where do you live? The concert is live."
for d in r.resolve(text):
    print(d.start, d.end, d.text, d.reading.ipa if d.reading else d.reason)
print(r.render(text))                    # SSML with IPA
print(r.render(text, format="misaki"))   # Kokoro
print(r.render(text, format="espeak"))   # eSpeak NG
```

Use `python3 -m pip install .` in a virtual environment for another project.
The wheel contains the library and TSV tables. The repository includes the datasets, weights and research tools.

## Choose sounds independently

The initial profiles use broad US English and non-rhotic British English.
Both use the same word senses. Select a matching voice for the rest of the text.
The US regional settings below are independent. Unspecified settings leave the words to the downstream engine.

| Setting | Choices | Scope of the pilot |
| --- | --- | --- |
| pin-pen | distinct, merged | pin/pen, tin/ten, him/hem |
| cot-caught | distinct, merged | cot/caught, stock/stalk, don/dawn |
| postvocalic-r | retained, linking | car, far, bar, star, park, start, hard |
| aunt | ant, ahnt | aunt |

```sh
python3 -m openpron resolve 'My aunt caught a pen.' --profile examples/speaker.json
python3 -m openpron resolve 'Restart the network router.' --accent examples/american-variant.tsv
python3 -m openpron resolve 'The plunge router is ready.' --dialect en-GB --format misaki
```

Edit [a speaker profile](examples/speaker.json) or add a [word-specific override](examples/american-variant.tsv).
The profiles neither infer origin nor reproduce an entire region's accent. The linking rule estimates vowel onset from spelling.
Tempo, intonation, vowel movement and voice quality still depend on the voice engine.

## Train and improve

The core has 126 rules, 32 spellings and 59 readings. The regional table adds 20 optional words.
The [367 synthetic examples](corpus/README.md) cover grammar, meaning, technical vocabulary and neighboring sentences.
The optional classifier makes a choice when rules lack evidence. It can make mistakes.
Leave it disabled for applications that require an explicit rule. Equal-priority conflicts always cause abstention.

```sh
python3 -m openpron resolve 'Join a live session.' --rules models/candidate.tsv --model models/combined.json
python3 -m unittest discover -s tests -v
```

The [training guide](BENCHMARK.md) shows how to build the weights, discover rules, and reproduce each score.
Use the [contribution guide](CONTRIBUTING.md) to correct an entry or add contrasting examples.

## Integrate with a voice system

Apply resolved spans before normal text-to-speech conversion. Preserve the original text when a decision is unknown.
Use trusted plain text with the Misaki and eSpeak adapters. They reject existing brackets.
For US word-aligned ARPAbet with positions and alternatives, supply a local [CMUdict](https://github.com/cmusphinx/cmudict) dictionary.

```sh
python3 -m openpron resolve 'We live here.' --cmu assets/cmudict.dict
```

The offline kit includes that file. For an ordinary checkout, see the [pinned revision](NOTICE.md).
The adapter selects the first CMUdict variant for ordinary words and marks missing words as `oov`.
The core has no general number expansion or pronunciation generator for new words.

Optional demos require a local Kokoro-FastAPI server on port 8880. The two-engine check also uses the `espeak-ng` executable.
Run `python3 -m tools.voices` for both dialects or `python3 -m tools.regional_demo` for regional contrasts.
Only the supplied sample text goes to the local speech server.

## License

The original code, examples, dataset and model weights use [Apache 2.0](LICENSE).
Read [the external notices](NOTICE.md) for upstream materials and separately sourced recordings.
