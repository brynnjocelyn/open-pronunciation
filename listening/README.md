# Testing regional speech

A community can include many speech patterns. Invite speakers to describe the varieties they use and hear regularly.
Keep regional familiarity, time spent in the community, and speaking style separate.
Do not assign a variety from an address. Do not collect legal names or precise locations for this test.

## Reference recordings

[Citizen DJ](https://citizen-dj.labs.loc.gov/loc-american-english-dialect-recordings/use/) provides selected historical recordings from the Library of Congress Center for Applied Linguistics collection.
Run the optional download from the repository root. Allow about 500 MB of disk space.

```sh
python3 -m tools.references local/historical
```

The downloader retrieves selected WAV segments and writes an index of catalog IDs, state, duration, checksums and source links.
Locations describe catalog items. They do not verify where each participant learned to speak.
Some items contain several voices. Multiple items can contain the same speaker. Screen clips before use.
Historical speech cannot represent current usage by itself. Concord, Massachusetts is not a Boston city sample.
The catalog selection has no Baltimore items. The repository omits all reference audio.
Read the [collection terms](https://citizen-dj.labs.loc.gov/loc-american-english-dialect-recordings/use/) before reuse.
This project uses historical clips only as listening references.

## Collect new examples

Recruit several unrelated adult volunteers in each community. Include different ages, neighborhoods and speech styles.
Get separate permission for listening, acoustic measurements, training and publication.
Record the permitted uses and withdrawal procedure outside the repository.
A voice can identify its speaker. Keep recordings private unless participants explicitly agree to public release.

Record the same prompt twice at a comfortable pace. Include an informal conversation as a separate sample.
Use a stable microphone and quiet room. Save uncompressed WAV and retain the recording settings.
Separate speakers across training and evaluation. Exclude everyone whose speech contributed to the voice from its independent reference set.

- [Boston prompts](boston.tsv) contrast a pause, following consonant, following vowel and word-internal position.
  The optional linking rule approximates one pattern described by [BYU](https://vose.byu.edu/varieties/boston-english/).
  It uses spelling to estimate vowel onset. It covers seven words and does not model the entire accent.
- [Baltimore prompts](baltimore.tsv) compare the vowel in “two” across consonant contexts, including before L.
  [Research on Baltimore speech](https://journals.linguisticsociety.org/proceedings/index.php/PLSA/article/download/6069/5912) describes variation even within communities.
  Measure vowel duration and the first two formants at 20%, 50% and 80% of each vowel.
  Compare trajectories within speakers first. Check alignments by ear. These prompts have no attached recordings or measured targets yet.

## Blind comparisons

Use the same speaker model, phrase, rate, processing and playback level for both conditions.
Vary one feature. Do not compare different texts or engines to isolate a single accent change.
Keep a separate set of natural recordings as listening anchors. Include unchanged pairs to check consistency.

Create a tab-separated file under `local/` with columns `prompt`, `reference` and `candidate`.
Give each prompt an ID. Use paths relative to the table for two PCM WAV files with matching settings.

```sh
python3 -m tools.listen prepare local/pairs.tsv local/panel-01
python3 -m tools.listen score local/panel-01
```

Generate a fresh directory per listener. Give the listener only the `listener/` subdirectory.
Keep the answer key private. Put the returned ratings in `listener/ratings.tsv`.
Pass multiple panel directories to `score` for one community and condition at a time.
Scores are candidate minus reference. Each listener has equal weight. Empty results mean nobody rated a pair.
Report the number of listeners and prompts, regional familiarity, individual variation, and uncertainty with any public result.
No human panel has evaluated this release.

The [catalog index](historical.tsv) covers 193 segments from 50 catalog items in 11 states. It totals about 34 minutes.
Run `python3 -m tools.pilot` once with local Kokoro to generate a four-pair linking-R pilot under `local/pilot/`.
