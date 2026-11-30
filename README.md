# The One-Liner Room: Funniest Programmer Joke

[![make.fun](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?ref=susay21)
[![rank](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/shusay12/makefun-u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?ref=susay21)
[![reward](https://make.fun/badge/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/shusay12/makefun-u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?ref=susay21)

Entry for the [make.fun](https://make.fun/bounty/u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802?ref=susay21) bounty **"The One-Liner Room: Funniest Programmer Joke"**: one line of programmer comedy, capped at 140 characters, judged pairwise by an AI judge. Deadline 2026-12-01T12:05:00Z (19:05 WIB Tue 1 Dec 2026).

## The entry

> I asked the AI to fix my bug; now I have two bugs and a confident explanation of why both are features.

103 characters. A programmer asks an AI assistant to fix one bug and ends up with two bugs plus a confident explanation that both are features — the twist lands in the last few words, in the voice of someone telling the story at their desk.

## What `main.py` does

`main.py` (Python 3.13, standard library only, no network, no randomness) writes the fixed entry line to `entry.txt` in `$MAKEFUN_OUTPUT_DIR` (or `/output` if unset). It validates the competition gate first — 1–140 characters, a single non-blank line — then verifies the write byte-exactly by reading the file back and comparing it, and re-validates the text read back from disk, failing loudly instead of shipping an invalid entry.

## Run

```sh
python3 main.py
# writes /output/entry.txt

MAKEFUN_OUTPUT_DIR=run1 python3 main.py
# writes run1/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
