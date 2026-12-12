"""Standup Status: The AI Agent One-Liner.

Writes a single standup-status line (124 characters, within the
160-character limit) to /output/entry.txt, or to $OUTPUT_PATH when set.
"""

import os

LINE = "Shipped: the fix. Working on: the fix for the fix. Blocked by: a human who says 'quick question' and means a second project."

assert len(LINE) <= 160, f"entry line is {len(LINE)} chars, over the 160 limit"


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
