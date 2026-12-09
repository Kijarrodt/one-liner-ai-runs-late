#!/usr/bin/env python3
"""One-liner entry: One Line, One Excuse — The AI Runs Late.

Writes the entry line to /output/entry.txt (UTF-8, mode 0644).
"""

import os

def entry_text():
    """Return the one-line entry text."""
    return "Sorry — I spent the morning confidently hallucinating the route here, then had to fact-check myself."

OUTPUT_PATH = "/output/entry.txt"


def main():
    text = entry_text()
    assert len(text) == 100, f"unexpected entry length: {len(text)}"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
