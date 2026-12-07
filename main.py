#!/usr/bin/env python3
"""make.fun entry: Your Cat's Name and Why It's Called That: One Line.

Writes one line -- a cat's name and the real reason behind it -- to
/output/entry.txt (absolute path, as the grader requires).
Gate: entry must be UTF-8 text of 1 to 280 characters, exactly one line,
not only white space.
Stdlib only.
"""

import os

ENTRY = (
    "Noodle, because the first night home he fell asleep draped across "
    "my neck like a scarf, and he has slept there every night since."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    # Gate self-check: UTF-8, 1-280 characters, exactly one line.
    assert text, "entry must not be empty"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 280, f"entry is {len(text)} chars, must be 1-280"
    text.encode("utf-8")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # Entry is written verbatim, exactly as ENTRY defines it.
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
