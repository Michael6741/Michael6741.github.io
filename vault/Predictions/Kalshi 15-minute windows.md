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

- Windows on record: 322 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 151 up / 171 down (47% up)
- Typical move last 24h: ±0.252%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 07:15–07:30 | $44,799.21 | $44,786.68 | -0.028% | DOWN |
| 12-18 07:00–07:15 | $44,769.17 | $44,799.21 | +0.067% | UP |
| 12-18 06:45–07:00 | $44,790.26 | $44,769.17 | -0.047% | DOWN |
| 12-18 06:30–06:45 | $44,874.96 | $44,790.26 | -0.189% | DOWN |
| 12-18 06:15–06:30 | $44,848.52 | $44,874.96 | +0.059% | UP |
| 12-18 06:00–06:15 | $44,784.70 | $44,848.52 | +0.142% | UP |
| 12-18 05:45–06:00 | $44,759.00 | $44,784.70 | +0.057% | UP |
| 12-18 05:30–05:45 | $44,514.55 | $44,759.00 | +0.549% | UP |

## ETH

- Windows on record: 322 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 163 up / 159 down (51% up)
- Typical move last 24h: ±0.279%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 07:15–07:30 | $1,429.95 | $1,428.38 | -0.110% | DOWN |
| 12-18 07:00–07:15 | $1,427.34 | $1,429.95 | +0.183% | UP |
| 12-18 06:45–07:00 | $1,428.16 | $1,427.34 | -0.057% | DOWN |
| 12-18 06:30–06:45 | $1,431.07 | $1,428.16 | -0.203% | DOWN |
| 12-18 06:15–06:30 | $1,431.09 | $1,431.07 | -0.001% | DOWN |
| 12-18 06:00–06:15 | $1,431.98 | $1,431.09 | -0.062% | DOWN |
| 12-18 05:45–06:00 | $1,430.75 | $1,431.98 | +0.086% | UP |
| 12-18 05:30–05:45 | $1,422.76 | $1,430.75 | +0.562% | UP |

Updated 2026-12-18 07:33 UTC. Data: `data/kalshi/windows15.csv`.
