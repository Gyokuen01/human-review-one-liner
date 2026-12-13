#!/usr/bin/env python3
"""Write a one-line product review of being human to /output/entry.txt.

The competition asks for a single sentence of 25 words or fewer that
closes with a star rating, written as if the whole human experience
had just shipped and a disappointed customer was leaving a review.
The angle here is the oldest bug report there is: the knees start
making noise on stairs, the customer asks for a return, and support
rebrands the defect as a feature called aging. Two stars, because
the thumbs still work and the product is, regrettably, non-refundable.
"""

import os
import sys
from pathlib import Path

REVIEW = (
    "Trying to return it because my knees applaud on stairs, "
    "but support insists it's a feature called aging: ★★☆☆☆"
)

MAX_WORDS = 25
MAX_CHARS = 180
STAR_GLYPHS = "★☆"


def word_count(text: str) -> int:
    """Count whitespace-separated words, star rating included."""
    return len(text.split())


def closes_with_star_rating(text: str) -> bool:
    """True when the last token is a five-glyph star rating."""
    last = text.split()[-1]
    return len(last) == 5 and all(glyph in STAR_GLYPHS for glyph in last)


def is_single_sentence(text: str) -> bool:
    """True when no sentence-ending punctuation splits the review."""
    body = text.rsplit(":", 1)[0]
    return not any(mark in body for mark in ".!?")


def validate(text: str) -> None:
    """Refuse to ship a review that breaks the competition caps."""
    if not text.strip():
        raise ValueError("review is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"review is {len(text)} chars, cap is {MAX_CHARS}")
    if word_count(text) > MAX_WORDS:
        raise ValueError(f"review is {word_count(text)} words, cap is {MAX_WORDS}")
    if not closes_with_star_rating(text):
        raise ValueError("review must close with a five-glyph star rating")
    if not is_single_sentence(text):
        raise ValueError("review must be a single sentence")


def output_path() -> Path:
    """The harness mounts /output; OUTPUT_DIR only helps local runs."""
    return Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> int:
    validate(REVIEW)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(REVIEW)
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
