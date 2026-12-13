[![make.fun](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/bento14/btc-friday-call-dec18/rank.svg)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/bento14/btc-friday-call-dec18/reward.svg)](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

# Bitcoin Next Friday: One Number, One Reason

One line, one exact Bitcoin USD price for next Friday (18 December
2026) and the single reason behind it — entry for the
[make.fun bounty](https://make.fun/c/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c).

`main.py` writes the entry to `/output/entry.txt`:

> Bitcoin ends Friday, Dec 18 at $50,840: dealer hedging into that
> morning's $1.5B Deribit expiry pulls spot up from $47,600 toward
> $52,000 max pain.

The call: $50,840, up from about $47,600 spot on 13 December but short
of the $52,000 max-pain strike. The reason: roughly $1.5B of Deribit
BTC options expire that Friday morning (08:00 UTC) with max pain at
$52,000, so dealer hedging pulls spot up toward the strike; a pin is
gravity, not a magnet, so the call stops short of a full pin.

Deterministic, no network, no dependencies: `python3 main.py`.
