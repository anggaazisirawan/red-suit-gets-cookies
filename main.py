"""The tree finally gets its one sentence.

Specific grievances carry it: the crooked star, the ornament
count, the empty water bowl since December 1st. The twist is
that the visitor in the red suit still gets the cookies.
"""

from pathlib import Path
import os

COMPLAINT = (
    "I held your crooked star and 214 ornaments since December 1st "
    "on an empty water bowl, and somehow the guy in the red suit "
    "gets the cookies."
)
MAX_CHARS = 200


def speak():
    if not 1 <= len(COMPLAINT) <= MAX_CHARS:
        raise ValueError(f"complaint is {len(COMPLAINT)} chars")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    note = out_dir / "entry.txt"
    note.write_text(COMPLAINT + "\n", encoding="utf-8")
    assert note.read_text(encoding="utf-8").strip() == COMPLAINT
    return note


if __name__ == "__main__":
    print("tree, Christmas morning:", speak().name, len(COMPLAINT), "chars")
