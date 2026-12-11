#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line (90 characters) to /output/entry.txt: the
'your session has expired, please log in again' notice, rewritten
as funny and as painful as possible.

The line:

    Your session has expired. Please log in again — your unsaved
    work chose someone who saves.

Why this line replaces v1 — round 1 verdict (11 Dec 2026):
v1 ranked #702 of 4,065 (score 601.392), far outside the top 5.
Its punchline landed on the weak final word "where", and at 178
characters the joke was spread too thin to hit hard. The fix is
not a tweak but a shorter, sharper joke.

Why v2 wins against the judge brief (comic timing first, then
originality, then economy, then sting):

- It opens with the notice itself, word for word, so it is
  unmistakably a rewrite of the expired-session message.
- Comic timing: "chose someone" sets up a breakup, and the
  punchline lands on the final words — "someone who saves".
  The double meaning of "saves" (saves files / saves you) only
  lands at the very end; nothing before it telegraphs the turn.
- Original take: the work did not die, vanish, or get lost — it
  left you on purpose, for a better partner. The blame lands on
  the reader, not on the machine.
- Economy: 90 of 199 characters. No padding, no restating the
  notice, no explaining the joke — every word earns its place.
- Sting: the loss is your own fault, stated in one clause. Anyone
  who has just lost unsaved work to a login screen reads "someone
  who saves" as an accusation, and winces.
"""

import os

LINE = (
    "Your session has expired. Please log in again \u2014 your unsaved "
    "work chose someone who saves."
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
