#!/usr/bin/env python3
"""Late Again: The One-Line Excuse Contest -- entry program.

Writes one funny one-line excuse for being late to /output/entry.txt.

The line, designed against the judge's brief (most important first):
  1. A genuinely funny excuse someone could really say out loud.
  2. A fresh twist: not "my alarm didn't go off" (heard a hundred times),
     but the alarm itself giving up on its owner.
  3. Instantly relatable: ordinary mornings, the alarm, the snooze button.
  4. Crisp and quotable: one setup clause, one punchline, no padding.
  5. Natural said out loud: the punchline lands on a parallel echo
     ("if I'm not getting up, neither is it").
One sharp, specific detail -- the fifth snooze -- carries the joke,
instead of a pile of absurd twists.
"""

import os
from pathlib import Path

EXCUSE = (
    "My alarm gave up on me \u2014 after the fifth snooze it decided "
    "that if I'm not getting up, neither is it."
)


def main() -> None:
    """Write the excuse to /output/entry.txt (OUTPUT_PATH overrides for tests)."""
    text = EXCUSE.strip()
    if not (1 <= len(text) <= 160):
        raise SystemExit(f"entry must be 1-160 characters, got {len(text)}")
    if text != text.strip() or "\n" in text:
        raise SystemExit("entry must be a single line with no surrounding space")
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
