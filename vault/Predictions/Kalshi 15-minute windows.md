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

- Windows on record: 1630 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.215%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 02:15–02:30 | $49,206.07 | $49,186.41 | -0.040% | DOWN |
| 01-01 02:00–02:15 | $49,128.99 | $49,206.07 | +0.157% | UP |
| 01-01 01:45–02:00 | $49,086.72 | $49,128.99 | +0.086% | UP |
| 01-01 01:30–01:45 | $49,164.67 | $49,086.72 | -0.159% | DOWN |
| 01-01 01:15–01:30 | $49,193.36 | $49,164.67 | -0.058% | DOWN |
| 01-01 01:00–01:15 | $49,183.60 | $49,193.36 | +0.020% | UP |
| 01-01 00:45–01:00 | $49,182.88 | $49,183.60 | +0.002% | UP |
| 01-01 00:30–00:45 | $49,393.82 | $49,182.88 | -0.427% | DOWN |

## ETH

- Windows on record: 1630 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.224%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 02:15–02:30 | $1,589.61 | $1,588.35 | -0.079% | DOWN |
| 01-01 02:00–02:15 | $1,586.32 | $1,589.61 | +0.207% | UP |
| 01-01 01:45–02:00 | $1,583.72 | $1,586.32 | +0.164% | UP |
| 01-01 01:30–01:45 | $1,588.88 | $1,583.72 | -0.325% | DOWN |
| 01-01 01:15–01:30 | $1,592.37 | $1,588.88 | -0.219% | DOWN |
| 01-01 01:00–01:15 | $1,591.64 | $1,592.37 | +0.046% | UP |
| 01-01 00:45–01:00 | $1,595.55 | $1,591.64 | -0.245% | DOWN |
| 01-01 00:30–00:45 | $1,599.64 | $1,595.55 | -0.256% | DOWN |

Updated 2027-01-01 02:35 UTC. Data: `data/kalshi/windows15.csv`.
