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

- Windows on record: 1634 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 339 up / 333 down (50% up)
- Typical move last 24h: ±0.203%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 03:15–03:30 | $49,272.82 | $49,263.40 | -0.019% | DOWN |
| 01-01 03:00–03:15 | $49,289.18 | $49,272.82 | -0.033% | DOWN |
| 01-01 02:45–03:00 | $49,241.65 | $49,289.18 | +0.097% | UP |
| 01-01 02:30–02:45 | $49,186.41 | $49,241.65 | +0.112% | UP |
| 01-01 02:15–02:30 | $49,206.07 | $49,186.41 | -0.040% | DOWN |
| 01-01 02:00–02:15 | $49,128.99 | $49,206.07 | +0.157% | UP |
| 01-01 01:45–02:00 | $49,086.72 | $49,128.99 | +0.086% | UP |
| 01-01 01:30–01:45 | $49,164.67 | $49,086.72 | -0.159% | DOWN |

## ETH

- Windows on record: 1634 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.204%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 03:15–03:30 | $1,592.34 | $1,592.89 | +0.035% | UP |
| 01-01 03:00–03:15 | $1,592.85 | $1,592.34 | -0.032% | DOWN |
| 01-01 02:45–03:00 | $1,592.18 | $1,592.85 | +0.042% | UP |
| 01-01 02:30–02:45 | $1,588.35 | $1,592.18 | +0.241% | UP |
| 01-01 02:15–02:30 | $1,589.61 | $1,588.35 | -0.079% | DOWN |
| 01-01 02:00–02:15 | $1,586.32 | $1,589.61 | +0.207% | UP |
| 01-01 01:45–02:00 | $1,583.72 | $1,586.32 | +0.164% | UP |
| 01-01 01:30–01:45 | $1,588.88 | $1,583.72 | -0.325% | DOWN |

Updated 2027-01-01 03:34 UTC. Data: `data/kalshi/windows15.csv`.
