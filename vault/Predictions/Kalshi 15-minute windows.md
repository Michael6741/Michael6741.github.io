---
tags: [kalshi, predictions, generated]
---
# Kalshi 15-minute windows

*Written by `bot/kalshi15.py` every hour; hand edits are lost.* Read only: no account, no bets.

Kalshi's 15-minute markets (KXBTC15M, KXETH15M) ask whether [[Bitcoin]] or Ether ends the window at or
above Kalshi's **target price**: the 60-second average of CF Benchmarks' real-time index just before
the window opens. The final price is the same average just before it closes.
Live view: the 15-minute panel on the home page (live Kalshi inside the desktop app).

## BTC

- Windows on record: 514 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 245 up / 269 down (48% up)
- Typical move last 24h: ±0.139%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 07:15–07:30 | $46,430.94 | $46,425.22 | -0.012% | DOWN |
| 12-20 07:00–07:15 | $46,498.07 | $46,430.94 | -0.144% | DOWN |
| 12-20 06:45–07:00 | $46,581.19 | $46,498.07 | -0.178% | DOWN |
| 12-20 06:30–06:45 | $46,642.03 | $46,581.19 | -0.130% | DOWN |
| 12-20 06:15–06:30 | $46,624.17 | $46,642.03 | +0.038% | UP |
| 12-20 06:00–06:15 | $46,444.80 | $46,624.17 | +0.386% | UP |
| 12-20 05:45–06:00 | $46,372.55 | $46,444.80 | +0.156% | UP |
| 12-20 05:30–05:45 | $46,308.37 | $46,372.55 | +0.139% | UP |

## ETH

- Windows on record: 514 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 263 up / 251 down (51% up)
- Typical move last 24h: ±0.180%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 07:15–07:30 | $1,543.17 | $1,543.02 | -0.010% | DOWN |
| 12-20 07:00–07:15 | $1,546.43 | $1,543.17 | -0.211% | DOWN |
| 12-20 06:45–07:00 | $1,549.86 | $1,546.43 | -0.221% | DOWN |
| 12-20 06:30–06:45 | $1,552.86 | $1,549.86 | -0.193% | DOWN |
| 12-20 06:15–06:30 | $1,551.26 | $1,552.86 | +0.103% | UP |
| 12-20 06:00–06:15 | $1,545.82 | $1,551.26 | +0.352% | UP |
| 12-20 05:45–06:00 | $1,542.95 | $1,545.82 | +0.186% | UP |
| 12-20 05:30–05:45 | $1,540.49 | $1,542.95 | +0.160% | UP |

Updated 2026-12-20 07:34 UTC. Data: `data/kalshi/windows15.csv`.
