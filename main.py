#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single mouth-watering sentence describing the one best
real-world upgrade for a packet of instant noodles to /output/entry.txt.

The upgrade: one jammy six-minute egg, its golden yolk melting into the
steaming broth — a real home-cook move, vividly described, and the single
focus of the sentence.
"""

import os

ENTRY = (
    "Crack a jammy six-minute egg over the steaming noodles so its golden "
    "yolk melts into the broth, turning a cheap packet silky, rich, and "
    "restaurant-worthy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
