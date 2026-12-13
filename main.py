"""One-line product review of being human, written to entry.txt.

The review is a single sentence of at most 25 words that closes
with a star rating, per the bounty brief. The joke pairs the two
3 o'clocks every human knows: drained by mid-afternoon, then wide
awake before dawn replaying an old embarrassment, with no warranty
to claim against.
"""

import os

ENTRY = (
    "Battery dead by 3 p.m., yet wide awake at 3 a.m. replaying "
    "embarrassing moments from 2009, and the warranty expired at "
    "birth (1/5 stars)."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)} characters, {len(ENTRY.split())} words)")


if __name__ == "__main__":
    main()
