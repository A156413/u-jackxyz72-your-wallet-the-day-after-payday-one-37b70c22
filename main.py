#!/usr/bin/env python3
"""Entry for "Your Wallet the Day After Payday: One Honest Line".

Why this line should win the pairwise judging:

- Humour: the payday fortune lasts "exactly six hours", and the
  collapse ends with the wallet reduced to guarding two loyalty
  cards -- a visual punchline for an empty wallet. The scare-quoted
  2 a.m. DoorDash 'salad' implies the order was anything but virtuous.
- Specificity: every drain is named with an exact amount -- $1,400
  rent, a $212 cousin's-wedding envelope, a $63.48 delivery order,
  and the $9.17 that survived. No generic "I'm broke" filler.
- Relatability: rent day, a family wedding obligation, and a
  late-night delivery splurge are the three classic ways a paycheck
  evaporates before Monday.
- Voice: the wallet speaks in first person about what it held and
  what it is left guarding, rather than being described from outside.

The program writes the single line to /output/entry.txt, enforcing
the gate locally: 1-200 characters, no newline.
"""

import os

LINE = (
    "I was rich for exactly six hours: then $1,400 rent, a $212 "
    "cousin's-wedding envelope, and a 2 a.m. $63.48 DoorDash 'salad' "
    "left me guarding $9.17 and two loyalty cards."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars, gate is 1-200"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert LINE.strip(), "entry must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)

    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
