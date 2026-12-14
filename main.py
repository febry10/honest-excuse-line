"""The Honest Excuse — writes one honest excuse line to /output/entry.txt."""

import os

LINE = "I did the whole thing, then closed the tab without saving because I was sure it had autosaved."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
