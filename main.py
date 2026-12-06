#!/usr/bin/env python3
"""Entry for make.fun — The Worst Sentence in a Code Review.

Writes one single-sentence line to /output/entry.txt: the worst thing a
reviewer could say out loud about a pull request. The joke is specific to
real review work — approving a PR whose CI build is red — and it is
something a tired reviewer would genuinely say: the build is always red,
so red has stopped meaning anything at all. The program is deterministic:
same line, same output, every run.
"""

import os
import re
import sys

LINE = (
    "I approved the PR even though CI is red, because CI is always red "
    "and red is basically our green now."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def validate(text: str) -> str:
    """The gate wants 1-280 chars of UTF-8 text; the brief wants one line."""
    text = text.strip()
    if not text:
        raise ValueError("entry is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the 280 cap")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Exactly one sentence: a single sentence-ending mark, at the very end.
    if len(re.findall(r"[.!?]", text)) != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be exactly one sentence")
    return text


def main() -> int:
    try:
        text = validate(LINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
