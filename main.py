#!/usr/bin/env python3
"""One-line late-reply excuse entry.

Design: the joke turns on a category error. Wine rewards patience, so
letting something sit can sound almost responsible; a text message does
the opposite and goes stale. Putting those two clocks in one short
sentence gives a fresh excuse that still sounds like something a person
would actually send a friend: apologetic first, absurd second, and over
before it needs explaining.
"""

import os
from pathlib import Path

# Final line, polished from the first draft: "fine wine" makes the
# patience sound deliberate and faintly pretentious, and "spoil" lands
# the milk half as a verb instead of a comparison that trails off.
# It stays well under the 160-character gate so it snaps off in a
# single breath, and it opens by owning the late reply outright.
EXCUSE = (
    "Sorry for the late reply — I let your message age like fine wine, "
    "forgetting texts spoil like milk."
)

MAX_CHARACTERS = 160


def check_line(line: str) -> str:
    """Return the line unchanged, or fail loudly if it breaks the gate."""
    if not line.strip():
        raise ValueError("the excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    if len(line) > MAX_CHARACTERS:
        raise ValueError(
            f"the excuse is {len(line)} characters; the cap is {MAX_CHARACTERS}"
        )
    # The brief bans links and handles; a stray one would sink the
    # line before the joke is even read, so refuse to ship it.
    lowered = line.lower()
    if "http" in lowered or "www." in lowered or "@" in line:
        raise ValueError("the excuse must carry no link or handle")
    return line


def output_path() -> Path:
    """Where the grader expects the entry text.

    MAKEFUN_OUTPUT_DIR wins when the harness sets it; otherwise the
    competition's fixed /output directory is used.
    """
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    return directory / "entry.txt"


def main() -> None:
    line = check_line(EXCUSE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
