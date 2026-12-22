"""Write the kitchen perfumery bounty entry to the output directory."""

import os
from pathlib import Path

ENTRY = """Sunroom Bouquet No. 36: original, inspired by J'adore's public notes, not its proprietary formula. Morning light: sparkling fruit, luminous petals, warm skin-soft glow. One 10ml roller: 7.5g fractionated coconut oil + 36 drops cosmetic-grade oils (craft-store oils work).

Base: musk 2, vanilla 3, cedar 1, blackberry 1.
Heart: jasmine 5, lily-of-the-valley 2, tuberose 3, freesia 2, rose 2, orchid 1, plum 1, violet 1.
Top: pear 4, melon 3, magnolia 1, peach 2, mandarin 1, bergamot 1.

Nearly half the drops are heart, so the bouquet leads; the top sparkles briefly, one-drop accents deepen without muddle, the base warms, never heavy. Method: add carrier + base, swirl; add heart, swirl; add top, cap, roll gently between palms—never shake. Macerate 10 days, cool and dark, rolling daily. Roll on pulse points; soft 4–6 hour wear. Patch-test inner forearm 24 hours; stop if irritated.
"""


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    with open(output_dir / "entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
