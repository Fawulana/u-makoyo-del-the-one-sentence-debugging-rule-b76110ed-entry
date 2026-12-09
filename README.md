[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Fawulana/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed-entry/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/Fawulana/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed-entry/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

## What it does

`main.py` writes one debugging rule to `/output/entry.txt`:

> A zero exit code with no output is a silent failure — assert the artifact exists, is non-empty, and is newer than its input before you trust the run.

The rule names a real, time-wasting trap — a step that exits 0 while producing nothing — and hands over a concrete move usable the same day: check the artifact exists, is non-empty, and is newer than its input before trusting the run. One sentence, 149 characters, well under the 200-character cap.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Requires Python 3.13 (or any Python 3). No dependencies, no network, no input files.

## Deterministic and offline

The program writes the same fixed string on every run: no randomness, no time, no environment reads, no network. Running it twice produces byte-identical output.

## Links

- Bounty: https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed
- https://make.fun
