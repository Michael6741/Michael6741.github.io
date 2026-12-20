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

- Windows on record: 518 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 248 up / 270 down (48% up)
- Typical move last 24h: ±0.137%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 08:15–08:30 | $46,607.60 | $46,563.15 | -0.095% | DOWN |
| 12-20 08:00–08:15 | $46,528.29 | $46,607.60 | +0.171% | UP |
| 12-20 07:45–08:00 | $46,508.76 | $46,528.29 | +0.042% | UP |
| 12-20 07:30–07:45 | $46,425.22 | $46,508.76 | +0.180% | UP |
| 12-20 07:15–07:30 | $46,430.94 | $46,425.22 | -0.012% | DOWN |
| 12-20 07:00–07:15 | $46,498.07 | $46,430.94 | -0.144% | DOWN |
| 12-20 06:45–07:00 | $46,581.19 | $46,498.07 | -0.178% | DOWN |
| 12-20 06:30–06:45 | $46,642.03 | $46,581.19 | -0.130% | DOWN |

## ETH

- Windows on record: 518 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 266 up / 252 down (51% up)
- Typical move last 24h: ±0.171%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 08:15–08:30 | $1,551.70 | $1,549.76 | -0.125% | DOWN |
| 12-20 08:00–08:15 | $1,550.24 | $1,551.70 | +0.094% | UP |
| 12-20 07:45–08:00 | $1,548.12 | $1,550.24 | +0.137% | UP |
| 12-20 07:30–07:45 | $1,543.02 | $1,548.12 | +0.331% | UP |
| 12-20 07:15–07:30 | $1,543.17 | $1,543.02 | -0.010% | DOWN |
| 12-20 07:00–07:15 | $1,546.43 | $1,543.17 | -0.211% | DOWN |
| 12-20 06:45–07:00 | $1,549.86 | $1,546.43 | -0.221% | DOWN |
| 12-20 06:30–06:45 | $1,552.86 | $1,549.86 | -0.193% | DOWN |

Updated 2026-12-20 08:34 UTC. Data: `data/kalshi/windows15.csv`.
