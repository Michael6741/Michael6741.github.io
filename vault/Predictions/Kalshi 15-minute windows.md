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

- Windows on record: 1670 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 337 up / 335 down (50% up)
- Typical move last 24h: ±0.143%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 12:15–12:30 | $49,425.70 | $49,361.67 | -0.130% | DOWN |
| 01-01 12:00–12:15 | $49,405.57 | $49,425.70 | +0.041% | UP |
| 01-01 11:45–12:00 | $49,470.98 | $49,405.57 | -0.132% | DOWN |
| 01-01 11:30–11:45 | $49,512.18 | $49,470.98 | -0.083% | DOWN |
| 01-01 11:15–11:30 | $49,577.12 | $49,512.18 | -0.131% | DOWN |
| 01-01 11:00–11:15 | $49,512.75 | $49,577.12 | +0.130% | UP |
| 01-01 10:45–11:00 | $49,463.05 | $49,512.75 | +0.101% | UP |
| 01-01 10:30–10:45 | $49,397.43 | $49,463.05 | +0.133% | UP |

## ETH

- Windows on record: 1670 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 343 up / 329 down (51% up)
- Typical move last 24h: ±0.171%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 12:15–12:30 | $1,613.84 | $1,612.64 | -0.074% | DOWN |
| 01-01 12:00–12:15 | $1,612.01 | $1,613.84 | +0.114% | UP |
| 01-01 11:45–12:00 | $1,614.22 | $1,612.01 | -0.137% | DOWN |
| 01-01 11:30–11:45 | $1,617.20 | $1,614.22 | -0.184% | DOWN |
| 01-01 11:15–11:30 | $1,618.45 | $1,617.20 | -0.077% | DOWN |
| 01-01 11:00–11:15 | $1,617.32 | $1,618.45 | +0.070% | UP |
| 01-01 10:45–11:00 | $1,614.14 | $1,617.32 | +0.197% | UP |
| 01-01 10:30–10:45 | $1,611.73 | $1,614.14 | +0.149% | UP |

Updated 2027-01-01 12:33 UTC. Data: `data/kalshi/windows15.csv`.
