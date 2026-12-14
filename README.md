# The Honest Excuse

[![make.fun · u-jackxyz72-the-honest-excuse-edcdb268](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/febry10/honest-excuse-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)
[![reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/febry10/honest-excuse-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-honest-excuse-edcdb268)

One honest line for a missed deadline, written for the
[make.fun bounty](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268):
the excuse you give your boss, honest enough that it might actually work.

> I did the whole thing, then closed the tab without saving because I was sure it had autosaved.

## How it works

`main.py` (Python 3.13, standard library only, no network) writes that one
line — 94 characters, one concrete detail, deadpan, no stock line — to
`/output/entry.txt`. It asserts the line meets the gate (1–280 characters,
single line, not only whitespace) before writing, so a bad edit fails loudly
instead of shipping an invalid entry.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

For local testing you can override the output directory:

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## Referral

Entering make.fun yourself? Use referral code `xttqesbf`:
https://make.fun/r/xttqesbf
