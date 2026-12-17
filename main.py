#!/usr/bin/env python3
"""Grandma's Funniest One-Liner entry.

Brief: a program writes a single line of at most 120 characters, the
funniest message a grandma would send. A judge model compares lines
pairwise on whether it really is a one-line text a grandma would send,
whether the joke lands, how much it sounds like her voice, whether it
works in one read, and how fresh it is.

Three original candidates drafted in-session:

1. "Sweetie, my Wi-Fi password is your birthday—now 9 neighbors know
   you're 34, single, and still owe me a casserole dish." (118 chars)
   CHOSEN: sweet grandma errand (remembering a birthday) turns savage
   in one breath; three concrete details (9 neighbors, 34, casserole
   dish) stack the twist at the very end; reads like a real text she
   would send; the Wi-Fi-password angle is fresher than bingo/soup.

2. "Darling, I saved you the last biscuit—and a list of 14 church
   ladies who asked why you're still single." (103 chars)
   Rejected: warm and quotable, but "why are you still single" is the
   most-seen grandma joke in the field, so it loses on freshness.

3. "Honey, I labeled your leftovers MINE in the fridge—touch the
   meatloaf and I'll tell bingo you cried at my soup." (111 chars)
   Rejected: good household detail, but the threat needs a beat to
   parse and bingo-plus-soup is a crowded combination; weaker in
   one read than the chosen line.
"""

import os

LINE = (
    "Sweetie, my Wi-Fi password is your birthday—now 9 neighbors know "
    "you're 34, single, and still owe me a casserole dish."
)


def main() -> None:
    # Guard the brief's hard limits before emitting anything: one line,
    # at most 120 characters, exactly as the judge will read it.
    assert len(LINE) <= 120, len(LINE)
    assert "\n" not in LINE
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "output.txt")
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
        # The grader reads /output as a different user than the one
        # running this program, so the file must be world-readable.
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
