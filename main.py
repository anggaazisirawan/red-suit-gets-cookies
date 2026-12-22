#!/usr/bin/env python3
# The tree has been holding everything up since December 1st.
# This script simply hands in its formal complaint.

import os

COMPLAINT_PARTS = [
    "I held your crooked star and 214 ornaments since December 1st on an empty water bowl,",
    "and somehow the guy in the red suit gets the cookies.",
]
LIMIT = 200


def assemble_tree_complaint():
    """Join the two halves of the grievance into a single line."""
    text = " ".join(COMPLAINT_PARTS)
    if len(text) > LIMIT:
        raise ValueError(f"complaint too long: {len(text)} > {LIMIT}")
    return text


def main():
    line = assemble_tree_complaint()
    assert len(line) <= LIMIT
    destination = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(destination, exist_ok=True)
    with open(os.path.join(destination, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
