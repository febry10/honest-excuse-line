"""The Honest Excuse — writes one honest excuse line to /output/entry.txt."""

import os

LINE = "I did the whole thing, then closed the tab without saving because I was sure it had autosaved."

# The gate requires 1-280 UTF-8 characters, one line, not only whitespace.
# Fail loudly here (during the build, not at grading) if the line ever
# stops meeting it, so a future edit cannot silently ship an invalid entry.
assert 1 <= len(LINE) <= 280, "excuse line must be 1-280 characters"
assert LINE.strip(), "excuse line must not be only whitespace"
assert "\n" not in LINE, "excuse must be a single line"


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
