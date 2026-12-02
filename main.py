"""The Microwave's Best Excuse -- make.fun one-liner entry.

Writes a single-line excuse (<= 280 chars) from a microwave that stopped
heating food but keeps spinning, to the entry output file.
"""

import os
import sys


MICROWAVE_ALIBI_SETUP = "The heating department quit mid-shift,"
MICROWAVE_ALIBI_PUNCHLINE = "so now I just spin the plate and look busy."


def locate_entry_destination():
    """Resolve where entry.txt goes, in grader order.

    1. $ENTRY_OUT (a file path, or a directory holding entry.txt)
    2. $MAKEFUN_OUTPUT_DIR (a directory holding entry.txt)
    3. /output/entry.txt
    4. ./entry.txt in the current working directory (last resort)
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    return "/output/entry.txt"


def compose_excuse_line():
    """Assemble the single-line excuse, exactly as it must be judged."""
    return "%s %s" % (MICROWAVE_ALIBI_SETUP, MICROWAVE_ALIBI_PUNCHLINE)


def write_entry(path, text):
    """Write the entry text to path, creating parent dirs as needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def main():
    text = compose_excuse_line()
    if not text or not text.strip():
        print("entry text is empty", file=sys.stderr)
        return 1
    if len(text) > 280:
        print("entry text exceeds 280 characters", file=sys.stderr)
        return 1
    path = locate_entry_destination()
    try:
        write_entry(path, text)
    except OSError:
        # /output may not exist or be writable in a local run; fall back
        # to the working directory only as a last resort.
        fallback = os.path.join(os.getcwd(), "entry.txt")
        if fallback != path:
            write_entry(fallback, text)
            path = fallback
        else:
            raise
    print(text)
    print("wrote entry to %s" % path, file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
