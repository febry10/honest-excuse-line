# The Honest Excuse

A small program that writes one line — the excuse you give your boss for
missing a deadline — to `/output/entry.txt`.

## Run

```sh
python3 -P -s main.py
```

This writes the excuse to `/output/entry.txt`. For local testing you can
override the output directory:

```sh
OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

## The line

> I did the whole thing, then closed the tab without saving because I was sure it had autosaved.
