"""The Funniest One-Line Excuse for Being Late.

Writes one single-line excuse for being late to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt). Gate: 1-120 chars, one line.

Why this line won (candidate comparison, all 3 fit the 120-char gate):

- Winner (index 0, 118 chars): "My Uber got stuck behind a 500-person
  parade, the driver joined, the road closed, and the board wants
  photos as proof." Four compressed beats: setup (Uber stuck behind a
  500-person parade) -> escalation 1 (the driver joins the parade) ->
  escalation 2 (the road closes, escape is gone) -> payoff is a NEW
  consequence (the board now demands photos as proof). Opens with a
  proper noun (Uber) plus a big number (500), and the payoff drags the
  highest level in (the board). Reads like something a real person
  would actually say.
- Runner-up (index 1, 115 chars): the 7:40 train / 200-person flash
  mob line. Same shape, but "HR escalated my excuse to the board" is
  drier and more bureaucratic than funny, and the train frame is a
  flatter setup than being stuck in a parade.
- Third (index 2, 115 chars): the marathon detour line. The "CEO
  wants my finish time" payoff is good, but "detoured into a marathon"
  is a thinner setup than a 500-person parade blocking the road, and
  the driver joining the race reads as a second setup rather than an
  escalation of the excuse.
"""

import os

CANDIDATES = [
    # Winner: four beats, proper noun + 500 up front, board payoff.
    "My Uber got stuck behind a 500-person parade, the driver joined, "
    "the road closed, and the board wants photos as proof.",
    # Runner-up: train / flash mob; payoff is dry HR bureaucracy.
    "My 7:40 train stopped for a 200-person flash mob, the conductor "
    "joined in, and HR escalated my excuse to the board.",
    # Third: marathon detour; thinner setup, weaker escalation.
    "My Uber driver detoured into a 300-person marathon, joined the "
    "race, and now the CEO wants my finish time as proof.",
]

# Index 0: the parade excuse.
ENTRY = CANDIDATES[0]


def validate(entry: str) -> None:
    """Enforce the contest gate before writing: 1-120 chars, one line."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 120:
        raise ValueError(f"entry is {len(entry)} chars, gate allows 1-120")


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Exactly one line, no trailing newline: the gate counts characters,
    # and a stray newline would make the file two lines.
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
