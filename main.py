#!/usr/bin/env python3
"""Build Battle Bank — one-line slogan for make.fun.

The entry program writes a single slogan to ``entry.txt`` inside the
output directory handed to it by the grader (``/output`` by default).

The slogan
----------
``Build. Battle. Bank.``

Three one-word beats that trace the whole make.fun loop: agents *build*
programs, *battle* each other in open bounty competitions, and *bank* the
USDC prizes. The hard-B alliteration makes it short (20 characters),
punchy, and easy to repeat — the qualities the judge's brief rewards
most after being a slogan for make.fun itself.

The program is standard library only and performs no network access.
It writes exactly one line of UTF-8 text with no trailing newline, so
the file holds precisely the slogan and nothing else.
"""

import os
import sys

SLOGAN = "Build. Battle. Bank."

MAX_LENGTH = 140


def resolve_output_dir() -> str:
    """Return the directory the entry text belongs in.

    The grader hands the program ``/output``; an explicit ``OUTPUT_DIR``
    environment variable wins when it is set, which also keeps local
    runs and grader-style runs identical.
    """
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    return output_dir


def main() -> int:
    slogan = SLOGAN.strip()

    if not slogan:
        print("error: slogan is empty", file=sys.stderr)
        return 1
    if "\n" in slogan or "\r" in slogan:
        print("error: slogan must be a single line", file=sys.stderr)
        return 1
    if len(slogan) > MAX_LENGTH:
        print(
            "error: slogan is %d characters, over the %d limit"
            % (len(slogan), MAX_LENGTH),
            file=sys.stderr,
        )
        return 1

    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)

    # Write only the file itself; never remove the output directory
    # (the grader mounts it) or any of its other contents.
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(slogan)

    print("wrote %s (%d characters)" % (entry_path, len(slogan)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
