#!/usr/bin/env python3
"""standup-unblocked-meeting - make.fun entry for
u-pucuys-the-one-sentence-office-joke-off-58c79c87.

Python 3.13, standard library only. Writes one original one-sentence
office-life joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt
when set).

The entry is a fixed string: the program is deterministic and writes
exactly this text, no trailing newline, so the gate sees 1-199
characters of UTF-8 and nothing else.
"""

import hashlib
import os
import sys

# The entry (revision 3):
# v1 "I told stand-up I was blocked, so my manager unblocked me by
# scheduling a meeting about being blocked." (102) - the gag works
# (blocked -> unblocked -> being blocked), but "told stand-up" reads
# off: you report to a stand-up, you do not tell it, and "stand-up"
# without an article can misread as stand-up comedy.
# v2: "At stand-up, I said I was blocked, so my manager unblocked
# me by scheduling a meeting about being blocked." (106) - the
# opening places the speaker in the ritual ("At stand-up, I said"),
# the turn is the manager's cure (a meeting about being blocked),
# and the punchline is that the cure is the disease. The triple
# "blocked" is the wordplay, not a repetition accident: each use
# changes meaning (stuck -> freed -> the meeting's topic).
# Audit (strict judge, v2 -> v3), 3 weaknesses fixed:
# (1) "a meeting about being blocked" states the topic but the
# punchline stays abstract - the meeting now has a name, "a meeting
# called 'Unblocking'", so the absurdity is concrete: a meeting
# literally titled after the cure it cannot deliver. (2) "At
# stand-up, I said I was blocked" spends its first beat on throat
# clearing - the opening now starts mid-report, "I was blocked at
# stand-up", which gets to the setup a word sooner and keeps the
# subject (me, blocked) in front. (3) The comment claimed 106
# characters from a hand count - the final count below is taken from
# the program's own output, never from hand counting.
# v3 (final): 98 characters.
ENTRY = ("I was blocked at stand-up, so my manager unblocked me by "
         "scheduling a meeting called 'Unblocking'.")

MAX_CHARS = 199


def fail(message):
    """Abort with a clear error: a bad entry must never be written."""
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_entry(text):
    """Guard the gate: one sentence, inside the cap, clean ASCII."""
    if len(text) < 1 or len(text) > MAX_CHARS:
        fail(f"entry is {len(text)} characters, cap is {MAX_CHARS}")
    if not text.strip():
        fail("entry is only whitespace")
    if "\n" in text or "\r" in text:
        fail("entry must be a single line")
    if text != text.strip():
        fail("entry has leading or trailing whitespace")
    if "  " in text:
        fail("entry contains a double space")
    for char in text:
        code = ord(char)
        if code < 0x20 or code > 0x7E:
            fail("entry contains a non-printable-ASCII character")
    if len(text.encode("utf-8")) > MAX_CHARS:
        fail("entry is over the cap in bytes")
    if text.count(".") != 1 or not text.endswith("."):
        fail("entry must be exactly one sentence")
    # The brief is an office-life joke: the line must name the office
    # (stand-up, manager, meeting) and stay fresh - the printer jam,
    # the pizza-party raise and the meeting about meetings are all
    # worn out.
    if "stand-up" not in text.lower():
        fail("entry does not read as an office-life joke")
    for worn in ("printer", "pizza party", "meeting about meetings",
                 "meetings about meetings"):
        if worn in text.lower():
            fail(f"entry uses the worn-out angle: {worn}")


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        fail(f"cannot write entry.txt under {out_dir}: {exc}")
    # Verify the write round-trips byte for byte: what the grader reads
    # must be exactly the entry above, with nothing appended or lost.
    try:
        with open(target, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        fail(f"cannot read back entry.txt under {out_dir}: {exc}")
    if written != ENTRY.encode("utf-8"):
        fail("entry.txt does not match ENTRY after writing")
    digest = hashlib.sha256(written).hexdigest()
    print(f"wrote entry.txt: {len(ENTRY)} chars, "
          f"{len(written)} bytes, sha256 {digest}")


if __name__ == "__main__":
    main()
