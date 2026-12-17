#!/usr/bin/env python3
"""Entry: Delete Prod, Say Please.

Writes one short, polite, funny line to /output/entry.txt for the judge.
The whole line is a module constant so the deliverable reads cleanly.
"""
import os

EXCUSE = "Deleted prod by accident - so sorry! The backups are safe, I've already updated my resume, and I'll be quietly deleting my account on my way out. Would you like a card?"

OUTPUT_FILE = "entry.txt"
VERSION = "1.0.0"


def compose_line():
    """Return the trimmed apology as one clean line.

    Kept in a helper so the exact wording lands in the deliverable unchanged.
    """
    return EXCUSE.strip()


def char_count():
    """Expose the length so the 200-character cap can be checked locally."""
    return len(compose_line())


def main():
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    target = os.path.join(out, OUTPUT_FILE)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(compose_line())


if __name__ == "__main__":
    main()
