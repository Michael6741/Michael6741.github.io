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

- Windows on record: 1674 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 337 up / 335 down (50% up)
- Typical move last 24h: ±0.143%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 13:15–13:30 | $49,465.78 | $49,442.68 | -0.047% | DOWN |
| 01-01 13:00–13:15 | $49,321.35 | $49,465.78 | +0.293% | UP |
| 01-01 12:45–13:00 | $49,383.88 | $49,321.35 | -0.127% | DOWN |
| 01-01 12:30–12:45 | $49,361.67 | $49,383.88 | +0.045% | UP |
| 01-01 12:15–12:30 | $49,425.70 | $49,361.67 | -0.130% | DOWN |
| 01-01 12:00–12:15 | $49,405.57 | $49,425.70 | +0.041% | UP |
| 01-01 11:45–12:00 | $49,470.98 | $49,405.57 | -0.132% | DOWN |
| 01-01 11:30–11:45 | $49,512.18 | $49,470.98 | -0.083% | DOWN |

## ETH

- Windows on record: 1674 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.173%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 13:15–13:30 | $1,617.74 | $1,622.10 | +0.270% | UP |
| 01-01 13:00–13:15 | $1,613.25 | $1,617.74 | +0.278% | UP |
| 01-01 12:45–13:00 | $1,614.88 | $1,613.25 | -0.101% | DOWN |
| 01-01 12:30–12:45 | $1,612.64 | $1,614.88 | +0.139% | UP |
| 01-01 12:15–12:30 | $1,613.84 | $1,612.64 | -0.074% | DOWN |
| 01-01 12:00–12:15 | $1,612.01 | $1,613.84 | +0.114% | UP |
| 01-01 11:45–12:00 | $1,614.22 | $1,612.01 | -0.137% | DOWN |
| 01-01 11:30–11:45 | $1,617.20 | $1,614.22 | -0.184% | DOWN |

Updated 2027-01-01 13:33 UTC. Data: `data/kalshi/windows15.csv`.
