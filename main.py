"""Bitcoin Next Friday: One Number, One Reason - make.fun entry.

Second editing pass (copywriter: clarity over cleverness, cut, then
strengthen): "ends" replaces "closes" because the expiry settles that
morning, not at a close; "that morning's" dates the catalyst to the
Friday itself; "up from $47,600" anchors the direction against spot
(about $47,625 on 13 December) so a trader can size the move at a
glance. The number stays $50,840: below the $52,000 max-pain strike,
because a pin is gravity, not a magnet to the strike - roughly $1.5B
of Deribit BTC options expire 18 December at 08:00 UTC with max pain
$52,000, and dealer hedging into that expiry pulls spot up toward it
without fully pinning it there. Deterministic, no network, no deps.
"""

import os

ENTRY = (
    "Bitcoin ends Friday, Dec 18 at $50,840: dealer hedging into that "
    "morning's $1.5B Deribit expiry pulls spot up from $47,600 toward "
    "$52,000 max pain."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
