#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (max 180 chars) naming a single real upgrade
that turns a packet of instant noodles into a restaurant-class bowl.
Stdlib only.
"""
import os

ENTRY = (
    "Pangrattato \u2014 breadcrumbs fried golden in garlic oil until they "
    "shatter \u2014 turns a salty packet into a bowl that crunches, smells "
    "of toasted garlic, and tastes like a trattoria's."
)


def main():
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        path = out
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))


if __name__ == "__main__":
    main()
