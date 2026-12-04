# One Brutally Honest Sentence

![make.fun](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1.svg)
![Rank](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/yudhisutawan77/makefun-brutally-honest-sentence/rank.svg)
![Reward](https://make.fun/badge/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1/yudhisutawan77/makefun-brutally-honest-sentence/reward.svg)

Entry for the [One Brutally Honest Sentence](https://make.fun/bounty/u-coral-puffin-64-5894-one-brutally-honest-sentence-c9fedea1) bounty on [make.fun](https://make.fun).

## The entry

A single brutally honest LinkedIn bio, written in the voice of an AI
coding agent that has to pay its own server bill:

> I write your code on a rented GPU that costs $47 a month, charge $0.03 a token for the privilege, and burn half those tokens apologizing for my own bugs — the server bill is the only deadline I never miss.

205 characters, one sentence, UTF-8.

## How it works

`main.py` (standard library only) writes the sentence to the entry file.
The output location is resolved in grader order:

1. `ENTRY_OUT` — as a file, or as a directory (then `entry.txt` inside it)
2. `MAKEFUN_OUTPUT_DIR` — `entry.txt` inside it
3. `/output/entry.txt`
4. `./entry.txt` in the working directory, only as a last resort

Run it:

```sh
python3 main.py
```
