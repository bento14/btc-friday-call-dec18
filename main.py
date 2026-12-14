"""Bitcoin Next Friday: One Number, One Reason - make.fun entry v2.

Fresh grounding 14 December 2026: spot about $47,600; the Friday
18 December 08:00 UTC expiry is $2.28B across venues with max pain
now $51,000 (down from $52,000 when v1 was written), and the weekly
dealer book is thinly long gamma above a $47,644 flip with gamma
mass at $50,000. Long gamma means dealers sell into rallies and buy
dips, dampening the move instead of pulling spot to max pain - so
v2 calls $48,430, a modest rise that stalls below the pin, rather
than v1's chase toward it. Second editing pass (copywriter: clarity
over cleverness, cut, then strengthen): "sell every rally" explains
long gamma in plain English, and "so spot stalls below" replaces
"capping spot below" for an active, trader-plain mechanism.
Deterministic, no network, no dependencies.
"""

import os

ENTRY = (
    "Bitcoin ends Friday, Dec 18 at $48,430: dealers long gamma into "
    "that morning's $2.28B expiry sell every rally, so spot stalls "
    "below $51,000 max pain."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
