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

- Windows on record: 318 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 150 up / 168 down (47% up)
- Typical move last 24h: ±0.255%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 06:15–06:30 | $44,848.52 | $44,874.96 | +0.059% | UP |
| 12-18 06:00–06:15 | $44,784.70 | $44,848.52 | +0.142% | UP |
| 12-18 05:45–06:00 | $44,759.00 | $44,784.70 | +0.057% | UP |
| 12-18 05:30–05:45 | $44,514.55 | $44,759.00 | +0.549% | UP |
| 12-18 05:15–05:30 | $44,534.17 | $44,514.55 | -0.044% | DOWN |
| 12-18 05:00–05:15 | $44,577.14 | $44,534.17 | -0.096% | DOWN |
| 12-18 04:45–05:00 | $44,642.16 | $44,577.14 | -0.146% | DOWN |
| 12-18 04:30–04:45 | $44,711.96 | $44,642.16 | -0.156% | DOWN |

## ETH

- Windows on record: 318 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 162 up / 156 down (51% up)
- Typical move last 24h: ±0.281%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 06:15–06:30 | $1,431.09 | $1,431.07 | -0.001% | DOWN |
| 12-18 06:00–06:15 | $1,431.98 | $1,431.09 | -0.062% | DOWN |
| 12-18 05:45–06:00 | $1,430.75 | $1,431.98 | +0.086% | UP |
| 12-18 05:30–05:45 | $1,422.76 | $1,430.75 | +0.562% | UP |
| 12-18 05:15–05:30 | $1,423.77 | $1,422.76 | -0.071% | DOWN |
| 12-18 05:00–05:15 | $1,425.26 | $1,423.77 | -0.104% | DOWN |
| 12-18 04:45–05:00 | $1,426.57 | $1,425.26 | -0.092% | DOWN |
| 12-18 04:30–04:45 | $1,428.06 | $1,426.57 | -0.104% | DOWN |

Updated 2026-12-18 06:34 UTC. Data: `data/kalshi/windows15.csv`.
