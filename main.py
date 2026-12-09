#!/usr/bin/env python3
"""One Line, One Whole Story — make.fun bounty entry.

Writes a single line holding a complete tiny story: a character (Mara),
a turn (loss into harvest), and an ending that reframes the opening.
"""

STORY = (
    "Mara planted the last seed the morning her husband left, "
    "and by harvest she finally understood: "
    "some things grow best after goodbye."
)


def main() -> None:
    import os

    # Gate check, mirroring the bounty scorer: UTF-8 text, 1-240 chars,
    # not whitespace-only. Fail loudly instead of writing an invalid entry.
    text = STORY.strip()
    assert 1 <= len(text) <= 240, f"entry length {len(text)} outside 1-240"
    assert text == STORY, "entry must be exactly one line, no trailing space"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
