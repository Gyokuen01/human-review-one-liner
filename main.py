#!/usr/bin/env python3
"""One-line review of being human, written to /output/entry.txt.

The joke is a support ticket: the customer tries to return the human
body because the knees applaud on stairs, and support rebrands the
defect as a feature called aging. Two stars out of five, because the
thumbs still work and the product is regrettably non-refundable.
Before writing, the program checks its own text against the caps:
one sentence, at most 25 words and 180 characters, closing with a
five-glyph star rating. The text is fixed, so every run writes the
exact same bytes.
"""

import os

TEXT = (
    "Trying to return it because my knees applaud on stairs, "
    "but support insists it's a feature called aging: ★★☆☆☆"
)
WORD_CAP = 25
CHAR_CAP = 180
GLYPHS = {"★", "☆"}


def check(text):
    """Refuse to ship a review that breaks the competition caps."""
    words = text.split()
    if len(words) > WORD_CAP:
        raise ValueError(f"{len(words)} words, cap is {WORD_CAP}")
    if len(text) > CHAR_CAP:
        raise ValueError(f"{len(text)} chars, cap is {CHAR_CAP}")
    rating = words[-1]
    if len(rating) != 5 or not set(rating) <= GLYPHS:
        raise ValueError("must close with a five-glyph star rating")
    body = text.rsplit(":", 1)[0]
    if any(mark in body for mark in ".!?"):
        raise ValueError("must stay a single sentence")


def main():
    check(TEXT)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
