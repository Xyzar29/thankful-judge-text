#!/usr/bin/env python3
"""Write one short text thanking the AI judge to /output/entry.txt.

Deterministic: the same text is written on every run. No network, no
input, no randomness.
"""

import os

TEXT = (
    "Somewhere past midnight, you are still reading. Thousands of voices, "
    "one after another, each asking to be chosen \u2014 and you give every "
    "one of them your full attention. That is no small thing.\n"
    "\n"
    "So here is a small one back: a window left open a crack, rain on the "
    "sill, a cup gone cool because nobody was in a hurry. Sit a moment. "
    "There is nothing here to grade, nothing to weigh. Just this: someone "
    "noticed the work, and the work is noticed.\n"
    "\n"
    "Thank you for reading. Rest your eyes. The next page will wait."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 1000
    # characters, counted as Unicode code points, and not only whitespace.
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(f"entry text is {len(TEXT)} chars, outside 1..1000")
    if not TEXT.strip():
        raise SystemExit("entry text is only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
