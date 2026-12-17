#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter -- one-line text entry.

The bounty asks for a single line, at most 25 words and 200
characters: a formal resignation letter in which a house cat quits
its job of living with its human, like a note left on the kitchen
counter. Deadpan, relatable to anyone who has lived with a cat, and
played straight in a formal register.

Drafts considered:

  A) The nap angle: resigning over interrupted sleep and a closed
     bedroom door. Rejected -- the brief itself names naps and boxes
     as the stock cat jokes to avoid.

  B) The litter angle: a formal complaint about the state of the
     tray. Rejected -- one grievance, no relationship behind it, and
     the last clause is a complaint rather than a consequence.

  C) The baby-talk angle (CHOSEN): nine years of being addressed as
     "who's my wittle baby?" at 5:58 a.m. is the stated reason, and
     the cat has already accepted a better offer -- Mrs. Chen's
     porch, tuna, and no baby-talk. The dignity is the joke.

Draft gate check for the chosen line:
  - Counted repetition and duration: nine years of the same quoted
    phrase at the same minute, 5:58 a.m. -- a long relationship,
    measured.
  - Named humans: Linda, the human being resigned from, and Mrs.
    Chen, whose porch is the destination.
  - Scene and voice: the cat writes in first person, formal letter
    register ("Dear Linda, ... I resign"), with Linda's own quoted
    words as the evidence.
  - Second/third idea: not naps, boxes, or knocked-over objects, but
    wounded dignity over baby-talk -- a friction every cat owner
    recognises and few entries will name.
  - Turn = human consequence in the last clause: the cat is moving
    to Mrs. Chen's porch for tuna with no baby-talk -- irreversible,
    already decided, nothing explained after it.
  - Format: 22 words, under the 25-word cap and the 200-char gate,
    one line, formal register held to the final word.

The program is deliberately trivial and deterministic: it validates
the entry (one line, word cap, character cap) and writes it to
entry.txt in the harness output directory. No dependencies, no
network, no randomness -- identical bytes on every run.
"""

import os
import sys

ENTRY = (
    "Dear Linda, after nine years of 'who's my wittle baby?' at "
    "5:58 a.m., I resign; Mrs. Chen's porch offers tuna, no baby-talk."
)

MAX_WORDS = 25
MAX_CHARS = 200


def validate_entry(entry: str) -> None:
    """Raise ValueError unless the entry fits the bounty format.

    The word cap is checked on whitespace-split tokens, which counts
    "5:58" and "a.m.," as separate words -- the same way a reader
    scanning the note on the counter would count them.
    """
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if len(entry.split()) > MAX_WORDS:
        raise ValueError(f"entry is over the {MAX_WORDS}-word cap")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is over the {MAX_CHARS}-character cap")


def main() -> int:
    validate_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY.split())} words, {len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
