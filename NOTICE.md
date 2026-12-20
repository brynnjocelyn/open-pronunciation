# Provenance

The original examples were written for this project. They contain no narration history.
The pronunciation entries are draft US English transcriptions. The optional Misaki column targets the [Misaki](https://github.com/hexgrad/misaki) phone inventory.
The project includes no voice weights or narrator configuration.

The benchmark uses [WikipediaHomographData](https://github.com/google-research-datasets/WikipediaHomographData), Google Inc., revision `8f008f021e88f8b71118a27ae655f1f3121162bc`.
Gorman, Mazovetskiy and Nikolaev (2018), [Improving Homograph Disambiguation with Supervised Machine Learning](https://aclanthology.org/L18-1215/).
The sentences originate from English Wikipedia contributors. The offline kit includes derived classifier weights and the upstream Apache license and authors file.
The converter changes byte offsets to character offsets and maps selected labels to local senses. The kit omits the original sentences.
Model features can contain individual words and word pairs.

The optional offline kit includes the unmodified [CMU Pronouncing Dictionary](https://github.com/cmusphinx/cmudict) at revision `74790861f652b15e4ac49015a90074ad62a27690`.
Copyright (C) 1993-2015 Carnegie Mellon University. All rights reserved.
The kit includes its full notice and redistribution conditions in `assets/CMUdict-LICENSE`.

The repository includes [derived weights](models/combined.json), the [upstream license](models/WikipediaHomographData-LICENSE) and [authors](models/WikipediaHomographData-AUTHORS).
This is not an official Google product.

The [historical index](listening/historical.tsv) points to the Library of Congress, American Folklife Center, Center for Applied Linguistics Collection.
The [Citizen DJ terms](https://citizen-dj.labs.loc.gov/loc-american-english-dialect-recordings/use/) apply separately to those recordings.
The index and download utility include no audio. No reference audio trained these models.

Design references include the [Misaki phone inventory](https://github.com/hexgrad/misaki/blob/main/EN_PHONES.md), [eSpeak NG](https://github.com/espeak-ng/espeak-ng),
[MIT materials on regional vowel variation](https://ocw.mit.edu/courses/24-914-language-variation-and-change-spring-2019/077c4cb464b5f9ef47b3d82cb60a20a3_MIT24_914s19_lec1.pdf),
[North Carolina State University teaching materials](https://cdn.chass.ncsu.edu/sites/linguistics.chass.ncsu.edu/documents/teacher_hi-res.pdf)
and the [Cambridge dictionary discussion of router](https://dictionary.cambridge.org/dictionary/english/router).
