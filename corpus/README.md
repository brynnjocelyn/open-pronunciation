# English contrast corpus, version 0.2

These 367 original, synthetic English examples focus on word meaning, sentence structure and technical writing.
They contain no natural speech or speaker records. The labels are editorial choices generated with AI assistance.
Independent speakers have not reviewed them. The project releases the text and annotations under [Apache 2.0](../LICENSE).

| Split | Grammar | Meaning | Technical | Neighboring sentences | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| [Training](train.jsonl) | 52 | 52 | 77 | 36 | 217 |
| [Validation](dev.jsonl) | 15 | 23 | 27 | 10 | 75 |
| [Test](test.jsonl) | 15 | 22 | 26 | 12 | 75 |

Each JSON line contains an ID, category, target spelling, sense, text and zero-based Unicode offsets.
The target equals `text[start:end]` after case folding. The optional `previous` and `following` fields carry adjacent sentences.
A context pair holds the target sentence constant while changing the neighboring sentence and expected sense.
The splits share no exact target sentences. They share vocabulary and constructions. Each split covers all 59 core readings.
The separate regression suite reuses some training examples. It does not count toward the corpus size.

Use these files to develop and test a pronunciation selector. Use the shared sense ID to look up the correct dialect mapping.
The texts are short, balanced by design and often contain explicit cues.
They cannot establish performance on real conversations, estimate regional frequencies or train a voice by themselves.
