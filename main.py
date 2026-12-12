#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line (144 characters) to /output/entry.txt: the
'your session has expired, please log in again' notice, rewritten
as funny and as painful as possible.

The line:

    Your session has expired. We remembered your password, your
    device, and your cookie choices. Your three hours of work, we
    protected by deleting.

Why this line replaces v2 — round 2 verdict (12 Dec 2026):
v2 ("your unsaved work chose someone who saves", 90 characters)
ranked #1,251 of 5,390 (score 479.466), far outside the top 5 and
worse than v1's #702. The breakup framing was abstract: no concrete
loss, nothing the reader had actually lived through, and the
punchline asked the judge to admire a double meaning instead of
feeling a sting. v1 scored higher with a concrete loss ("three
hours of unsaved work") even though its punchline word was weak.
So v3 keeps the concrete loss and changes the framing entirely:
not romance, not a missing-person report — the security hypocrisy
every user has lived.

Why v3 wins against the judge brief (comic timing first, then
originality, then economy, then sting):

- It opens with the notice itself, word for word, so it is
  unmistakably a rewrite of the expired-session message.
- Comic timing: the middle sentence is a list of trivial things
  the system proudly remembered — password, device, cookie
  choices. The list builds a rhythm of competence, then the last
  clause turns it: the one thing that mattered was "protected",
  and the punchline lands on the final word, "deleting". Nothing
  after it, nothing to soften it.
- Original take: the system is not forgetful, it is selective.
  It remembers everything that serves it and destroys the only
  thing that served you — and calls the destruction protection.
- Economy: 144 of 199 characters. Three short sentences, no
  padding, no restating the notice, no explaining the joke.
- Sting: "three hours of work" is a specific, lived loss, and
  "protected by deleting" names the exact insult of the real
  notice — your work was sacrificed in the name of your safety.
"""

import os

LINE = (
    "Your session has expired. We remembered your password, your "
    "device, and your cookie choices. Your three hours of work, we "
    "protected by deleting."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"entry must be 1-199 characters, got {len(LINE)}")
    if "\n" in LINE:
        raise SystemExit("entry must be exactly one line")
    # The punchline must stay on the final word; if a future edit
    # moves it, fail loudly instead of shipping a weaker line.
    if not LINE.endswith("protected by deleting."):
        raise SystemExit("punchline must end the line: 'protected by deleting.'")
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
