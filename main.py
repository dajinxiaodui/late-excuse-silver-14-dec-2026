#!/usr/bin/env python3
"""Write one funny excuse for being late.

The angle is a self-own rather than an external disaster: the speaker
was genuinely ready on time, and the only obstacle was sitting down
"for one minute". The closing detail -- waking up wearing one shoe --
is the concrete, deadpan proof of how that minute went.
"""

import os
from pathlib import Path

# One line, under the 140-character gate. "Ready on time" sets up a
# responsible narrator, "for one minute" is the fatal decision every
# reader recognises, and the single shoe lands the joke visually
# without needing an explanation afterwards.
EXCUSE = (
    "Sorry I'm late \u2014 I was ready on time, then sat down on the bed "
    "'just for one minute' and woke up 40 minutes later wearing one shoe."
)

MAX_CHARS = 140  # sealed gate: /output/entry.txt must be 1-140 characters


def main() -> None:
    # Self-check the gate before writing anything, so a future edit
    # that breaks it fails loudly here instead of silently.
    char_count = len(EXCUSE)
    assert 1 <= char_count <= MAX_CHARS, f"char count {char_count} outside 1-{MAX_CHARS}"
    assert "\n" not in EXCUSE, "excuse must be a single line"
    assert EXCUSE.strip(), "excuse must not be only whitespace"

    # The grader reads /output; MAKEFUN_OUTPUT_DIR stands in for it locally.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")

    print(EXCUSE)
    print(f"characters: {char_count}/{MAX_CHARS}")


if __name__ == "__main__":
    main()
