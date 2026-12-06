#!/usr/bin/env python3
"""What You'd Do With Your Last $100 -- make.fun entry.

The bounty asks for a single line of at most 280 characters
saying exactly what the entrant would spend their last $100
on, and why. A judge compares lines two at a time and keeps
the ones that are concrete, honest and understood on one
read, so vague good intentions lose to a line that names
real things and real amounts.

This program writes its line to /output/entry.txt, the path
the program/v1 harness reads, after auditing it: a single
non-empty line inside the 280-character cap. The line is a
fixed literal, so every run writes identical bytes.
Standard library only, no network, and the local fallback
path resolves from this file's own directory, never from
the working directory.
"""

import os
from pathlib import Path

# First draft: "I would invest it in myself: a course, a
# book, and the belief that small beginnings compound." It
# is exactly the vague good intention the brief warns
# against -- nothing in it could be bought, and no judge
# could picture it.
#
# Revision: spend the money on paper, in amounts that add
# up to the hundred. Food first, because nobody earns well
# hungry; phone credit second, because the work itself
# arrives through that phone; and the last thirty stays
# untouched in an envelope, because the honest use of a
# last $100 is buying one calm week in which to earn the
# next one. The audit below checks the three amounts in
# the line really do sum to 100.
LINE = (
    "Rice, eggs and coffee ($40) so I can think straight, "
    "phone credit ($30) because my work arrives through "
    "that phone, and $30 in an envelope marked 'do not "
    "touch' -- my last $100 buys one calm week to earn "
    "the next."
)

SPEND = (40, 30, 30)

MAX_CHARS = 280


def output_path() -> Path:
    """Return where the judged text must be written.

    Under the harness, /output is mounted and writable. Run
    by hand there is no such mount, so the text goes to an
    output folder beside this script instead.
    """
    harness_dir = Path("/output")
    if harness_dir.is_dir() and os.access(harness_dir, os.W_OK):
        return harness_dir / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def check_line(text: str) -> None:
    """Refuse any text the gate or the brief would refuse.

    Beyond the gate, the line must keep its own promise:
    the three amounts it names have to be the amounts in
    SPEND, and they have to total the hundred.
    """
    if not text.strip():
        raise SystemExit("entry text is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry text must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry text is {len(text)} chars, cap is {MAX_CHARS}"
        )
    if sum(SPEND) != 100:
        raise SystemExit("the amounts do not add up to $100")
    for amount in SPEND:
        if f"${amount}" not in text:
            raise SystemExit(f"amount ${amount} missing from line")


def main() -> None:
    check_line(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"({len(LINE)} chars -> {path})")


if __name__ == "__main__":
    main()
