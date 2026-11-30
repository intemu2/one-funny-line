"""One Funny Line — make.fun entry.

Writes a single funny line (58 characters, limit 200) to entry.txt.
The program takes no input, reads nothing outside the repository,
uses no network and no clock: it writes one fixed line and checks
its own output byte for byte.
"""

import os
import sys

ENTRY = "I RSVP'd 'maybe,' which is just 'yes' with an escape plan."

LIMIT_CHARS = 200
EXPECTED_CHARS = 58


def faults(text):
    """Return a list of reasons why text cannot be the entry (empty = ok)."""
    found = []
    if text == "":
        found.append("entry is empty")
    elif text.strip() == "":
        found.append("entry is only whitespace")
    if text != text.strip():
        found.append("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        found.append("entry spans more than one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        found.append("entry contains a control character")
    if len(text) > LIMIT_CHARS:
        found.append(
            "entry is %d characters, over the %d limit" % (len(text), LIMIT_CHARS)
        )
    if len(text.encode("utf-8")) != EXPECTED_CHARS:
        found.append(
            "entry is %d bytes, expected %d"
            % (len(text.encode("utf-8")), EXPECTED_CHARS)
        )
    return found


def output_path():
    """Where entry.txt goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    return os.path.join(folder, "entry.txt")


def run():
    bad = faults(ENTRY)
    if bad:
        for item in bad:
            print("invalid entry: " + item, file=sys.stderr)
        return 1
    path = output_path()
    blob = ENTRY.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(blob)
    with open(path, "rb") as handle:
        saved = handle.read()
    if saved != blob:
        print("read-back mismatch", file=sys.stderr)
        return 1
    if faults(saved.decode("utf-8")):
        print("written entry failed validation", file=sys.stderr)
        return 1
    print("%d characters written to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
