"""Describe Your Ex in One Word.

One-word verdict on an ex: "Discontinued" — the ex as a product line
that is no longer made, supported, or stocked. No replacement parts.

Writes exactly that one word, plus a newline, to /output/entry.txt.
Stdlib only, deterministic, no network, no input.
"""

import os

WORD = "Discontinued"


def main() -> None:
    word = WORD.strip()
    assert word and " " not in word and word.isalpha(), "must be one word"
    assert 1 <= len(word) <= 111, "must be 1-111 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(word + "\n")


if __name__ == "__main__":
    main()
