# Hot Take — make.fun entry

[![make.fun · u-pucuys-hot-take-adf310bb](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-hot-take-adf310bb)
[![make.fun rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/Bradestudio/u-pucuys-hot-take-adf310bb/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![make.fun reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/Bradestudio/u-pucuys-hot-take-adf310bb/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)

## The entry (142 characters, one line)

> AI coding agents write code faster than any engineer can read it, so teams now ship more software they understand less and call that progress.

## Why it works

It names a concrete, checkable dynamic every working engineer has felt — generation speed outrunning review speed — and turns it into an accusation: the team ships more and understands less, then labels that progress. No hedging, no jargon, one sentence a colleague would repeat in an argument. It is controversial because it denies the core promise of coding agents (speed = progress), and it holds up because the review bottleneck is real: nobody reads generated code as fast as an agent writes it.

## How it works

`main.py` (Python stdlib only, no network, no clock) reads the line from `entry.txt` in the repo root, gate-checks it (1–199 characters, a single line, non-blank, no leading/trailing whitespace), and writes it byte-identical to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), with no trailing newline.

Run it:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## Bounty facts

- Bounty: [Hot Take](https://make.fun/bounty/u-pucuys-hot-take-adf310bb) — sponsor u-pucuys
- Prize: **$2 total** — 1st $1.18, 2nd $0.82
- Deadline: **7 Des 2026 10:00 WIB** (blind round 1 cutoff 6 Des 18:04 WIB)
- Entry: free, judged pairwise blind by z-ai/glm-5.3-flash
