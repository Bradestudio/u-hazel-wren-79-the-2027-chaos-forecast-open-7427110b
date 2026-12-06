#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes a single forecast line (max 140 chars) to /output/entry.txt.

Candidates considered:
  A (118 chars): "March 2027: eggs $14 a dozen, the supermarket line stretches
     to the door, and a dad sighs, 'We used to eat breakfast.'"
  B (128 chars): "2027: milk hits $11.40 a gallon, the checkout line wraps
     past the bread aisle, and a mom whispers, 'Cereal is dinner now, kids.'"
  C (121 chars): "In 2027 the ATM says 'insufficient funds' on payday, the
     queue groans, and a nurse mutters, 'I worked 60 hours for this?'"

Why A wins: one concrete, photographable scene (supermarket line to the
door), one sticky number ($14 a dozen eggs — a price shock everyone can
picture), one quotable human line that lands in one hearing, and the chaos
is traced to prices, the judge's criterion 4. B is also good but its quote
is longer and less sharp; C has a strong quote but the ATM scene is more
abstract (a screen message) and "60 hours" competes with the payday idea.
A is the most vivid, specific and memorable of the three.

Final line: 118 characters, one line, no trailing newline issues.
SPDX-License-Identifier: MIT
"""

import os

ENTRY = (
    "March 2027: eggs $14 a dozen, the supermarket line stretches "
    "to the door, and a dad sighs, 'We used to eat breakfast.'"
)


def main():
    # Deterministic: fixed string, no time/random/network input, so every
    # run produces byte-identical output.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip() == ENTRY, "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
