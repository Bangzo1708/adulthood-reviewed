"""Adulthood, Reviewed in One Sentence — make.fun entry.

Writes a single one-sentence product review of being an adult to
/output/entry.txt. Stdlib only, no network, no input files.
"""

import os

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")

LINE = (
    "Would not recommend: adulthood is getting excited about a new "
    "vacuum, then crying over a $40 water bill."
)


def main() -> None:
    # Gate checks, mirroring the scorer: UTF-8, 1-160 chars, not only
    # whitespace, a single line, at most 25 words.
    assert 1 <= len(LINE) <= 160, f"length {len(LINE)} out of range"
    assert LINE.strip(), "entry must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert len(LINE.split()) <= 25, "entry must be at most 25 words"
    LINE.encode("utf-8")  # raises if the text is not valid UTF-8

    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(OUT_PATH, 0o644)


if __name__ == "__main__":
    main()
