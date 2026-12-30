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

- Windows on record: 1498 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 344 up / 328 down (51% up)
- Typical move last 24h: ±0.168%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 15:15–15:30 | $48,903.34 | $48,860.62 | -0.087% | DOWN |
| 12-30 15:00–15:15 | $49,072.88 | $48,903.34 | -0.345% | DOWN |
| 12-30 14:45–15:00 | $48,896.90 | $49,072.88 | +0.360% | UP |
| 12-30 14:30–14:45 | $48,923.20 | $48,896.90 | -0.054% | DOWN |
| 12-30 14:15–14:30 | $48,778.39 | $48,923.20 | +0.297% | UP |
| 12-30 14:00–14:15 | $48,726.80 | $48,778.39 | +0.106% | UP |
| 12-30 13:45–14:00 | $48,630.08 | $48,726.80 | +0.199% | UP |
| 12-30 13:30–13:45 | $48,536.95 | $48,630.08 | +0.192% | UP |

## ETH

- Windows on record: 1498 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 352 up / 320 down (52% up)
- Typical move last 24h: ±0.184%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 15:15–15:30 | $1,582.23 | $1,581.69 | -0.034% | DOWN |
| 12-30 15:00–15:15 | $1,584.90 | $1,582.23 | -0.169% | DOWN |
| 12-30 14:45–15:00 | $1,583.52 | $1,584.90 | +0.087% | UP |
| 12-30 14:30–14:45 | $1,587.55 | $1,583.52 | -0.254% | DOWN |
| 12-30 14:15–14:30 | $1,580.14 | $1,587.55 | +0.469% | UP |
| 12-30 14:00–14:15 | $1,578.70 | $1,580.14 | +0.091% | UP |
| 12-30 13:45–14:00 | $1,575.51 | $1,578.70 | +0.203% | UP |
| 12-30 13:30–13:45 | $1,572.70 | $1,575.51 | +0.179% | UP |

Updated 2026-12-30 15:34 UTC. Data: `data/kalshi/windows15.csv`.
