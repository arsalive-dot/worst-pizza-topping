"""Worst Pizza Topping entry.

Writes a single funny line pitching a terrible pizza topping to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line pitches the topping like a real menu item, then lands the joke
with a surprising turn: the topping itself has given up. It names the
pizza, names the topping, stays one sentence, and stays well inside the
competition's 1-200 character gate (101 characters).

The writer also self-checks the gate before writing: the entry must be
1-200 characters of non-whitespace UTF-8 text, or it refuses to write.
"""

import os


ENTRY = (
    "New: the Leftover Pizza Pizza \u2014 topped with last week's "
    "cold pizza, because even the topping gave up."
)


def main():
    # Gate self-check: 1-200 chars, not only whitespace.
    if not (1 <= len(ENTRY) <= 200 and ENTRY.strip()):
        raise SystemExit("entry fails the 1-200 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.replace(tmp, path)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
