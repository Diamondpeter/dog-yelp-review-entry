#!/usr/bin/env python3
"""A Dog's One-Line Yelp Review — make.fun entry.

One dog, one park, one stolen ball. The program writes a single
one-line Yelp review, in a dog's voice, to /output/entry.txt.

The review: a stranger at the park threw the dog's ball and expected
it back. The dog disagrees. The star rating is part of the joke —
one star for the audacity, five for the mud — and the last line
("I kept the ball") re-reads the whole review as a punchline.
"""

import os
import sys

REVIEW = (
    "The stranger at the park threw my ball and expected me to bring "
    "it back. One star for the audacity, five for the mud \u2014 "
    "I kept the ball."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    """Write the review to /output/entry.txt and report its length."""
    # The sealed scorer only accepts 1-200 UTF-8 characters, so refuse
    # to write anything outside that gate rather than ship a bad entry.
    if not 1 <= len(REVIEW) <= 200:
        print(f"Review is {len(REVIEW)} characters; must be 1-200.", file=sys.stderr)
        return 1
    if not REVIEW.strip():
        print("Review is blank.", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(REVIEW)
    print(f"Wrote {len(REVIEW)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
