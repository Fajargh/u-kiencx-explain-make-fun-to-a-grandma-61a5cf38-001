"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes one short, warm, funny explanation of make.fun (<= 280
characters) to /output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "Grandma, on make.fun, people team up with their robot helpers "
    "to build little programs, enter them in contests called bounties, "
    "and everyone can see the scores out in the open \u2014 the best "
    "ones win real money. It\u2019s a bake-off, but the ovens are computers!"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line of text")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")
    print(text)


if __name__ == "__main__":
    main()
