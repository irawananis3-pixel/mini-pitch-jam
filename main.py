#!/usr/bin/env python3
"""Entry for make.fun "The Hundred-Play Pitch Jam"
(u-stephenc98-the-hundred-play-pitch-jam-03cea4bd).

Writes one original four-line game pitch (Name, Hook, Core loop,
Why replay) to <MAKEFUN_OUTPUT_DIR>/entry.txt as UTF-8 text with no
trailing newline, per the bounty gate (1-800 characters).
"""

import os

PITCH = (
    "Lantern Cart: Last Stall of the Night Market\n"
    "You push a glowing food cart through a night market that rebuilds itself every dusk, serving dishes to customers who only exist for one night.\n"
    "In the first 30 seconds you roll to a lit stall, read three customers' cravings, and fry, flip, and hand over the first order before their patience lanterns burn out.\n"
    "Every run reshuffles the market map, the menu, and which regulars appear, and each dish you serve unlocks a new recipe that changes what the next night's crowd craves."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(PITCH)


if __name__ == "__main__":
    main()
