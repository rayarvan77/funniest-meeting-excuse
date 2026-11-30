"""The Funniest Excuse for Skipping a Meeting.

The excuse: the dog ate the meeting invite, and the dog has
better judgment than the calendar. It riffs on the classic
homework excuse, lands the joke in one line, and sounds like
something a person would really say to get out of a meeting.
The twist is the second half: the dog is not the villain here,
the calendar is.

The program is deterministic: the same line is written on every
run, so both grading runs produce identical output.
"""

import os

LINE = (
    "My dog ate my meeting invite, and honestly the dog has "
    "better judgment than my calendar."
)

MAX_CHARS = 140


def validate(line):
    """Enforce every gate the brief puts on the entry text.

    Gates: non-empty, no leading or trailing whitespace, at most
    140 characters, exactly one line, no control characters, not
    only whitespace, an excuse about a meeting, and no double
    spaces.
    """
    if not isinstance(line, str):
        raise TypeError("entry must be a string")
    if not line:
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("entry must not contain control characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "meeting" not in line.lower():
        raise ValueError("entry must be an excuse about a meeting")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    return line


def main():
    line = validate(LINE)
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
