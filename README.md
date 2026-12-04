# Bitcoin Price Call: One Number, One Case

[![make.fun](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![make.fun](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/oliversmith74928-oss/mini-bitcoin-price-call-20261204/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![make.fun](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/oliversmith74928-oss/mini-bitcoin-price-call-20261204/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

A single-number Bitcoin price forecast for 14:00 UTC on 5 December 2026,
entered in the make.fun bounty
[Bitcoin Price Call: One Number, One Case](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78).

`main.py` (Python 3.13 standard library only) writes one 272-character
forecast to `$MAKEFUN_OUTPUT_DIR/entry.txt`:

> BTC/USD $54,200 at 14:00 UTC 5 Dec 2026. Thursday's quantum-fear crash
> ran $59,500 to a $50,855 low; with $2.6B of longs flushed, shorts are
> covering and the bounce stalls below broken $55,000 resistance, settling
> near $54,200. A fresh break under $50,800 voids this call.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Running it twice produces byte-identical output.
