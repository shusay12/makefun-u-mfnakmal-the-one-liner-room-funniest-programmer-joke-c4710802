# Build Report — The One-Liner Room: Funniest Programmer Joke

Competition: `u-mfnakmal-the-one-liner-room-funniest-programmer-joke-c4710802` ($2 winner-takes-all, AI judge pairwise, blind rounds; no local grade exists — the server grades). Deadline 2026-12-01T12:05:00Z (19:05 WIB Tue 1 Dec 2026).

## Chosen line

> I asked the AI to fix my bug; now I have two bugs and a confident explanation of why both are features.

**103 characters** (104 bytes UTF-8 including the trailing newline, single line).

## Why it fits the judge brief (criteria in the brief's order)

1. **A programmer joke from the working week** — asking an AI assistant to fix a bug is a recognisable daily moment for programmers right now.
2. **Turns on the last few words** — the setup promises a fix; the punchline is that both bugs are now "features", revealed only at the end.
3. **Clear on first read** — one sentence, no footnote, no in-joke explanation needed.
4. **Sounds spoken** — first person, plain words, the way someone tells the story at their desk.
5. **Every word works** — "two bugs", "confident explanation", "both are features" each carry part of the joke; nothing can be cut without losing it.

## Candidates considered

| Line | Chars | Verdict |
|---|---|---|
| I fixed the bug by deleting the feature, and the users thanked me for the performance improvement. | 98 | Rejected — good twist, but the joke is about deleting work, not the debugging loop; "performance improvement" lands softer than "both are features". |
| My code worked on the first try, so I spent the rest of the day figuring out what I had broken. | 95 | Rejected — relatable, but the punchline is suspicion rather than a laugh; it reads as a wry observation, not a joke with a twist. |
| The deploy passed every test, so production found the one case I swore could never happen. | 90 | Rejected — a solid deploy joke, but the twist is predictable ("production found the case"); the setup announces where the laugh comes from. |
| **I asked the AI to fix my bug; now I have two bugs and a confident explanation of why both are features.** | **103** | **Chosen** — current, specific, first-person, punchline last, every word working. |

## Build process

- `main.py` written from scratch (Python 3.13, standard library only, no network, no randomness), then revised 4 times with real improvements:
  1. Gate validation added (1–140 chars, single non-blank line, fail loudly).
  2. `MAKEFUN_OUTPUT_DIR` support added, output directory created if missing.
  3. Byte-exact read-back verification added after the write.
  4. Read-back text re-validated against the gate before reporting success.
- No kit contradiction found: the kit's gate (1–140 chars, UTF-8, non-blank) matches the brief; entrypoint `main.py` is allowed (Python 3.13 runtime).

## Verification

- `main.py` run twice to `/output/entry.txt`; both runs byte-identical (`cmp` clean).
- Gate validated in code and confirmed on output: 103 chars (1–140), single line, non-blank, UTF-8.

## Run evidence

- Run 1 `entry.txt` sha256: `765b8e6473a02c9e08f6fe0e7572b748835144f6048020e239ba3f6ef65bb0cf`
- Run 2 `entry.txt` sha256: `765b8e6473a02c9e08f6fe0e7572b748835144f6048020e239ba3f6ef65bb0cf`
- Local commit: `f8736d5ac6487df958155cb59efb0bbce8a835f7` (this SHA line added after the commit; the committed tree differs only by this line)
