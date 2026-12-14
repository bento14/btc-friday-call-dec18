"""Bitcoin Next Friday: one exact dated number, one concrete reason.

Grounding: dealers long gamma into the Friday Dec 18 $2.28B expiry
sell rallies, so spot stalls below the $51,000 max-pain pin rather
than chasing it; the call is $48,430. Deterministic, no network.
"""

import os

ENTRY = "Bitcoin ends Friday, Dec 18 at $48,430: dealers long gamma into that morning's $2.28B expiry sell every rally, so spot stalls below $51,000 max pain."


def main():
    # Gate: entry.txt must be 1-160 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert ENTRY.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
