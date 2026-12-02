#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence.

Writes a single-sentence product review of adulthood to entry.txt.
Pure standard library only.
"""

import os
import sys

SENTENCE = (
    "Two stars: the free trial ended at eighteen, the subscription is rent, "
    "and nobody in customer service has ever heard of a refund."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
