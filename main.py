#!/usr/bin/env python3
"""One-Star Review, Written by the Cat — make.fun text bounty entry.

Writes the cat's one-star review of its owner's work-from-home setup
to /output/entry.txt and self-checks the bounty gate (1-130 chars,
roughly 20 words) before writing.
"""

import os
import sys

REVIEW = (
    "One star. My human's office has a terrible napping chair, "
    "lukewarm sunbeams, and meetings that interrupt my zoomies."
)


def main() -> int:
    text = REVIEW.strip()

    # Self-check 1: the gate — 1 to 130 characters, not only whitespace.
    assert 1 <= len(text) <= 130, f"entry length {len(text)} outside 1-130 chars"
    assert text.strip(), "entry is only whitespace"

    # Self-check 2: roughly 20 words, as the bounty asks.
    words = text.split()
    assert len(words) <= 20, f"entry has {len(words)} words, over the ~20-word ask"

    # Self-check 3: it reads as a cat's verdict on the home office —
    # a feline grievance (napping chair, sunbeams, zoomies) is present.
    assert "zoomies" in text and "napping chair" in text, "feline grievance missing"
    assert text.startswith("One star."), "entry must open as a one-star review"

    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")

    # Self-check 4: round-trip — what landed on disk is exactly the review.
    with open(out_path, encoding="utf-8") as f:
        written = f.read().strip()
    assert written == text, "round-trip mismatch: file differs from the review"
    assert written.encode("utf-8"), "entry must be valid UTF-8 text"

    print(f"Wrote {len(text)} chars, {len(words)} words to {out_path}:")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
