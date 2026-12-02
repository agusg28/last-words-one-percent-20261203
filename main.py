#!/usr/bin/env python3
"""Last Words at One Percent.

The line is the last words of a phone battery at 1% to its owner before
the screen goes black, spoken in the first person, directly to "you":
it held 1% for three hours and the owner still did not charge it, so the
death is the owner's fault. The turn lands on the last four words.
"""

import os

LINE = "I held 1% for three hours and you still didn't charge me, so this is on you."

GATE_MIN = 1
GATE_MAX = 200


def line_ok(text):
    if not isinstance(text, str):
        return "line is not text"
    if not text.strip():
        return "line is blank"
    if text != text.strip():
        return "line has stray space at an end"
    if "\n" in text or "\r" in text:
        return "line spans more than one line"
    if not GATE_MIN <= len(text) <= GATE_MAX:
        return "line is %d chars, gate is %d-%d" % (len(text), GATE_MIN, GATE_MAX)
    # The tie-break counts bytes, not characters, so gate on bytes too.
    # (This line is pure ASCII, so 76 chars == 76 bytes either way.)
    if not GATE_MIN <= len(text.encode("utf-8")) <= GATE_MAX:
        return "line is %d bytes, gate is %d-%d" % (len(text.encode("utf-8")), GATE_MIN, GATE_MAX)
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return "line is not UTF-8"
    return None


def main():
    problem = line_ok(LINE)
    if problem is not None:
        raise SystemExit("refusing to write a bad line: " + problem)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    # Read it back from disk and prove the file is exactly the line:
    # a write that silently changed a byte would be a different entry.
    with open(target, "rb") as handle:
        on_disk = handle.read().decode("utf-8")
    if on_disk != LINE:
        raise SystemExit("entry.txt on disk differs from the line")


if __name__ == "__main__":
    main()
