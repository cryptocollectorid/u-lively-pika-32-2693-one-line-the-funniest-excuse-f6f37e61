#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late to Work.

Candidates considered:
1. "Sorry I'm late — my toddler hid my car keys, negotiated a ransom of
   three cookies, and then forgot where the hostage was."
   Strong story arc, but a little busy for one breath.
2. "Sorry I'm late; my smart fridge locked me in negotiations over the
   last yogurt and I lost on points."
   Fresh and absurd, though the fridge premise needs a beat to land.
3. "Sorry I'm late. My alarm went off, I negotiated a snooze treaty,
   and then my cat violated it by sitting on my face."
   Funny, but alarm/cat material is well-trodden territory.
4. "I was on time until my GPS told me to recalculate my life choices
   and took the scenic route."
   Economical, but GPS jokes are familiar.
5. Winner: "Sorry I'm late — a goose blocked my car, held eye contact,
   and made it clear neither of us was going anywhere."

Why the winner won: it is instantly visual, specific, and economical.
The goose is a believable petty tyrant, "held eye contact" turns a
delay into a standoff, and the closing twist implicates the speaker
too — both parties are stuck, which is funnier than blaming traffic,
an alarm, or a dog. It avoids stock clichés, needs no setup, and the
joke lands in a single read well under the 160-character limit.
"""

import os

ENTRY = (
    "Sorry I'm late — a goose blocked my car, held eye contact, "
    "and made it clear neither of us was going anywhere."
)


def main() -> None:
    # Revision pass: also reject quotes/preamble so the judge sees the
    # bare excuse exactly as written, nothing around it.
    assert not ENTRY.startswith(('"', "'")), "no quotes around the entry"
    # Runtime asserts: exactly one line, within the 160-char limit.
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip() == ENTRY and ENTRY, "entry must be non-empty, unpadded"
    assert len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, limit is 160"

    # program/v1 standard output path; fall back beside this script locally.
    if os.path.isdir("/output"):
        out_path = "/output/entry.txt"
    else:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")

    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
