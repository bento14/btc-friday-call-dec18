[![make.fun](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/bento14/btc-friday-call-dec18/rank.svg)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/bento14/btc-friday-call-dec18/reward.svg)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

# Bitcoin Next Friday: One Number, One Reason

One line, one exact Bitcoin USD price for next Friday (18 December
2026) and the single reason behind it — entry for the
[make.fun bounty](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).

`main.py` writes the entry to `/output/entry.txt`:

> Bitcoin ends Friday, Dec 18 at $48,430: dealers long gamma into
> that morning's $2.28B expiry sell every rally, so spot stalls
> below $51,000 max pain.

The call: $48,430, a modest rise from about $47,600 spot that
stalls well below the $51,000 max-pain strike. The reason: $2.28B
of BTC options expire that Friday morning (08:00 UTC) and dealers
are long gamma into it, so they sell into rallies and dampen the
move instead of pulling spot up to the pin. One dated number, one
positioning reason, no range and no hedge — checkable against the
Friday print.

## Run

Deterministic, no network, no dependencies:

```sh
python3 -P -s main.py
```

This writes the one-line entry (149 characters) to
`/output/entry.txt`, falling back to a local `entry.txt` beside
`main.py` when `/output` is not writable.
