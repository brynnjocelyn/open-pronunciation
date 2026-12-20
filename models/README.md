# Open weights

Both JSON files contain averaged perceptron weights under [Apache 2.0](../LICENSE).
Each spelling maps to candidate labels and their feature weights. Label order gives the training frequency order and breaks ties.
A feature can contain a token or a word pair. Keep training on private material separate.

- [context.json](context.json) uses only the 153 original training rows. It covers 32 spellings.
- [combined.json](combined.json) uses the original rows followed by 14,487 WikipediaHomographData training targets. It covers 168 spellings.
  See [upstream notices](../NOTICE.md). The converter maps 26 upstream spellings into local senses.
  Six local spellings add new entries. The remaining upstream labels have no pronunciation mapping in this version.
- [candidate.tsv](candidate.tsv) adds one learned rule to the 104 base rules. [Validation report](../reports/improvement.json).

The classifier scores senses. A downstream voice engine produces audio.
The system uses no hosted inference. The score is a linear decision value and has no probability calibration.
Model fallback guesses when rules have no evidence. The resolver abstains on conflicting rules.
Use [the reproduction instructions](../BENCHMARK.md) to retrain either model. Do not reorder labels when editing the JSON.
