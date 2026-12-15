#!/usr/bin/env python3
"""Entry generator for the missed-call excuse contest.

The contest asks for a single funny line explaining why the
speaker missed a 9 a.m. call, capped at 120 characters.  This
script keeps the final line in one constant, validates it
before writing, and drops it into the output directory that
the judging harness expects (/output by default, overridable
through the MAKEFUN_OUTPUT_DIR environment variable so the
same script can be smoke-tested locally without root).

Design notes
------------
* The entry text is data, not logic, so it lives at module
  level where a reviewer can find and count it at a glance.
* Validation runs before any file is touched: an over-long
  or blank entry fails loudly instead of producing a bad
  submission artifact.
* The output file is written as UTF-8 with no trailing
  newline, matching how the entry would be pasted into a
  form field, and chmodded readable for the harness.
"""

import os
import sys
from pathlib import Path

# Hard cap from the contest rules; the entry below is 112.
MAX_LENGTH = 120

# The joke: a kitchen disaster two minutes before the call,
# escalating into an absurd sock-footed survival game.  The
# specific time (8:58) sells the panic better than "earlier".
ENTRY_STRING = (
    "Sorry — I dropped a full carton of eggs at 8:58 and spent "
    "the call playing salmonella Floor Is Lava in my socks."
)


def validate(entry: str) -> None:
    """Reject entries that would break the contest rules."""
    if not entry.strip():
        raise ValueError("entry is blank")
    if len(entry) > MAX_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} characters, limit is {MAX_LENGTH}"
        )
    if "\n" in entry:
        raise ValueError("entry must be a single line")


def output_directory() -> Path:
    """Where the harness expects entry.txt to appear."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_entry(entry: str, directory: Path) -> Path:
    """Write the entry atomically enough for a tiny artifact."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(entry, encoding="utf-8")
    target.chmod(0o644)
    return target


def main() -> int:
    validate(ENTRY_STRING)
    target = write_entry(ENTRY_STRING, output_directory())
    print(f"Wrote {len(ENTRY_STRING)}/{MAX_LENGTH} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
