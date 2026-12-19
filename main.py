"""Title: 1:5 Cold Brew, Served 1:1

Candidates considered:
1. 100g coffee to 400g water, 12 hours at room temperature, dilute 1:2 -
   a strong 1:4 concentrate, but room temperature varies too much to repeat.
2. 100g to 500g cold water, 18 hours in the fridge, dilute 1:1, with the
   coffee dust sifted out first - winner: balanced, repeatable, and sifting
   the fines tackles bitterness before extraction even starts.
3. 100g to 600g water, 16 hours, paper filter, dilute 1:1 - lighter cup;
   paper catches sediment but does less against bitterness.

Chosen: candidate 2, with "coarse sea salt" as the grind cue a home brewer
can actually see, and every required element kept inside 180 characters:
grams, grind, steep time, dilution ratio, anti-bitterness secret.

Revision note: "sift out dust to curb bitterness" became "sift out the dust,
that's the bitterness" - shorter, and it tells the brewer why in plain words.
"""

import os
from pathlib import Path

ENTRY = (
    "Grind like coarse sea salt; sift out the dust, that's the bitterness. "
    "Stir 100g into 500g cold water, steep 18 hours in the fridge, strain, "
    "mix concentrate and water 1:1."
)
LIMIT = 180


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} chars, limit {LIMIT})")


if __name__ == "__main__":
    main()
