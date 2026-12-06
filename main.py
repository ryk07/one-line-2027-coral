"""One Line, 2027 — gold prediction entry.

Writes a single original sentence (<= 200 characters) predicting
gold in 2027 to /output/entry.txt. Stdlib only; no process.cwd().
"""

import os

LINE = (
    "Gold clears $5,000 an ounce in 2027 \u2014 bought not by doomsday "
    "preppers in bunkers, but by central banks quietly selling the "
    "dollar they spent fifty years defending, one bar at a time."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"line is {len(text)} chars, must be 1-200"
    assert text == text.strip() and text, "line must not be only whitespace"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
