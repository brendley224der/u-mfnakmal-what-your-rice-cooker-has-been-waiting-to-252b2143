#!/usr/bin/env python3
"""What Your Rice Cooker Has Been Waiting to Say.

Writes one line (126 characters) to /output/entry.txt:
the rice cooker's line after years on the counter.
Pure standard library only.
"""

import os

LINE = (
    "Seven years I have steamed your rice and watched you burn "
    "the bottom every time. Tonight, the keep-warm light stays "
    "on for me."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE)
    print("wrote {} ({} chars)".format(path, len(LINE)))


if __name__ == "__main__":
    main()
