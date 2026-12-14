#!/usr/bin/env python3
"""The Honest Excuse — one line for a boss, honest enough to be unsafe.

Candidate selection (genuine): the field's obvious clusters — the easy 90%,
meetings about the deadline, tomorrow-me, green trackers, final_v2 filenames,
last-minute panic — were discarded first, because thousands of entries share
them and they blur together in pairwise judging. About ten fresh candidates
were drafted (see build-log.md), mixing the best version of a familiar premise
with novel ones, per the loss lessons: the narrator must act back rather than
complain, the stakes must be human (workload, trust, money), and the line must
stay short — one paradox readable in three seconds.

The winner keeps a sendable apology frame ("Sorry it's late:") so it is an
excuse a boss might actually accept, then confesses the act: the work was
finished early and deliberately hidden, because last time early delivery was
"rewarded" with three more deadlines by lunch. The paradox (early work,
late delivery) is the joke; the exact numbers (Monday at four, three
deadlines, by lunch) are the honesty; being punished with more work for
finishing fast is the recognisable working week.
"""

import os
import sys

LINE = (
    "Sorry it's late: I finished Monday at four and hid it; last time I "
    "delivered early, you rewarded me with three deadlines by lunch."
)


def check(line: str) -> None:
    """Gate guard: 1-280 characters, not blank, single line."""
    if not line.strip():
        sys.exit(1)
    if len(line) > 280:
        sys.exit(1)
    if "\n" in line or "\r" in line:
        sys.exit(1)


def main() -> None:
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
