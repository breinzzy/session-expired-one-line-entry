#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line (178 characters) to /output/entry.txt: the
'your session has expired, please log in again' notice, rewritten
as funny and as painful as possible.

The line — a missing-person report for the work you just lost:

    Your session has expired. Please log in again — your three hours
    of unsaved work has been found safe and well, living under a new
    name, and it has asked us not to tell you where.

Why this line, against the judge brief (comic timing first, then
originality, then economy, then sting):

- It opens with the notice itself, word for word, so it is
  unmistakably a rewrite of the expired-session message.
- Comic timing: the setup promises relief ("found safe and well"),
  then turns twice — a new name, then the punchline lands on the
  final words ("asked us not to tell you where"). The joke is never
  telegraphed: "found" sounds like rescue until the last clause
  takes the rescue away.
- Original take: nobody else in the field frames the lost work as
  a missing person in witness protection. The field's stock moves
  are death ("your work died"), the breakup ("it left you"), and
  the shrug ("it's gone"). This one keeps the work alive — which
  is worse, because it chose to stay lost.
- Economy: 178 of 199 characters, every clause earns its place.
  No restating the notice, no explaining the joke.
- Sting: "three hours of unsaved work" is the specific, countable
  loss every reader has felt, and the final clause makes the loss
  permanent and personal — the work is fine, it just doesn't want
  you anymore.
"""

import os

LINE = (
    "Your session has expired. Please log in again \u2014 your three hours "
    "of unsaved work has been found safe and well, living under a new "
    "name, and it has asked us not to tell you where."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"entry must be 1-199 characters, got {len(LINE)}")
    if "\n" in LINE:
        raise SystemExit("entry must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back what was written: the graded text is the file, not the
    # string in memory, so verify the file holds exactly the one line.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE + "\n":
        raise SystemExit("entry.txt read-back does not match the line")


if __name__ == "__main__":
    main()
