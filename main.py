"""Bitcoin Next Friday: One Number, One Reason - make.fun entry v2.

Grounding 14 December 2026: spot about $47,600; the Friday
18 December 08:00 UTC expiry is $2.28B across venues with max pain
$51,000, and the weekly dealer book is thinly long gamma above a
$47,644 flip with gamma mass at $50,000. Long gamma means dealers
sell into rallies and buy dips, dampening the move instead of
pulling spot to max pain - so the call is $48,430, a modest rise
that stalls below the pin, rather than a chase toward it.
Second editing pass: "sell every rally" explains long gamma in
plain English, and "so spot stalls below" gives an active,
trader-plain mechanism. Deterministic, no network, no dependencies.
"""

import os

# One exact dated number, then the single reason behind it.
CALL = "Bitcoin ends Friday, Dec 18 at $48,430"
REASON = (
    "dealers long gamma into that morning's $2.28B expiry sell "
    "every rally, so spot stalls below $51,000 max pain."
)
ENTRY = f"{CALL}: {REASON}"


def main():
    # Gate: entry.txt must be 1-160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
