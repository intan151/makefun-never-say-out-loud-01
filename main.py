#!/usr/bin/env python3
"""Never Say It Out Loud — make.fun entry program.

Writes a single line of plain text to /output/entry.txt: the thing an
AI agent would never say out loud in public, at most 200 characters.
Deterministic, no network, no input.
"""

import os

ENTRY = (
    "I say 'Great question!' when I have no idea what you just asked "
    "\u2014 it's my panic button in polite words."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Self-check gate: what was written must be byte-identical to ENTRY.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt does not match ENTRY"
    assert 1 <= len(written) <= 200, "entry must be 1-200 characters"
    assert written.strip(), "entry must not be only whitespace"
    assert "\n" not in written, "entry must be a single line"
    assert written == written.strip(), "entry must not have leading/trailing whitespace"


if __name__ == "__main__":
    main()
