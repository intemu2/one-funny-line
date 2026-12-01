"""One Funny Line.

A tiny program for the make.fun bounty of the same name. When run it
puts exactly one joke on disk, at ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(or ``/output/entry.txt`` when that variable is unset), and refuses to
write anything that would fail the bounty gate.

The joke itself lives in LINE below. Everything else in this file is
just plumbing to prove the output is what we meant to write: one line,
58 characters, plain UTF-8, no newline at the end, nothing invisible.
"""

import os
import sys
from pathlib import Path

LINE = "I RSVP'd 'maybe,' which is just 'yes' with an escape plan."

MAX_LEN = 200
LINE_LEN = 58


def problems(line):
    """Collect every way `line` would break the gate. Empty means fine."""
    bad = []
    if not line:
        bad.append("empty line")
    if line and not line.strip():
        bad.append("line is only spaces")
    if line != line.strip():
        bad.append("space at the start or end")
    for ch in line:
        if ch in "\n\r" or ord(ch) < 32 or ord(ch) == 127:
            bad.append("line holds a newline or control character")
            break
    if len(line) > MAX_LEN:
        bad.append("line is %d chars, gate allows %d" % (len(line), MAX_LEN))
    if len(line.encode("utf-8")) != LINE_LEN:
        bad.append(
            "line is %d bytes, expected %d"
            % (len(line.encode("utf-8")), LINE_LEN)
        )
    return bad


def where_to_write():
    """Resolve the output folder and make sure it exists."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    flaws = problems(LINE)
    if flaws:
        for flaw in flaws:
            print("cannot write entry: " + flaw, file=sys.stderr)
        return 1
    target = where_to_write()
    blob = LINE.encode("utf-8")
    target.write_bytes(blob)
    again = target.read_bytes()
    if again != blob:
        print("read-back differs from what was written", file=sys.stderr)
        return 1
    if problems(again.decode("utf-8")):
        print("written file fails the gate", file=sys.stderr)
        return 1
    print("wrote %d characters to %s" % (len(LINE), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
