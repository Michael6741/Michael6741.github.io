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

- Windows on record: 1206 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.117%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 14:15–14:30 | $49,773.19 | $49,738.87 | -0.069% | DOWN |
| 12-27 14:00–14:15 | $49,561.96 | $49,773.19 | +0.426% | UP |
| 12-27 13:45–14:00 | $49,414.90 | $49,561.96 | +0.298% | UP |
| 12-27 13:30–13:45 | $49,805.56 | $49,414.90 | -0.784% | DOWN |
| 12-27 13:15–13:30 | $49,814.97 | $49,805.56 | -0.019% | DOWN |
| 12-27 13:00–13:15 | $49,763.20 | $49,814.97 | +0.104% | UP |
| 12-27 12:45–13:00 | $49,804.55 | $49,763.20 | -0.083% | DOWN |
| 12-27 12:30–12:45 | $49,709.79 | $49,804.55 | +0.191% | UP |

## ETH

- Windows on record: 1206 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 54 up (YES) / 42 down (NO)
- Last 7 days: 361 up / 311 down (54% up)
- Typical move last 24h: ±0.133%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 14:15–14:30 | $1,592.16 | $1,594.25 | +0.131% | UP |
| 12-27 14:00–14:15 | $1,585.14 | $1,592.16 | +0.443% | UP |
| 12-27 13:45–14:00 | $1,577.02 | $1,585.14 | +0.515% | UP |
| 12-27 13:30–13:45 | $1,593.72 | $1,577.02 | -1.048% | DOWN |
| 12-27 13:15–13:30 | $1,593.01 | $1,593.72 | +0.045% | UP |
| 12-27 13:00–13:15 | $1,591.35 | $1,593.01 | +0.104% | UP |
| 12-27 12:45–13:00 | $1,592.19 | $1,591.35 | -0.053% | DOWN |
| 12-27 12:30–12:45 | $1,590.62 | $1,592.19 | +0.099% | UP |

Updated 2026-12-27 14:36 UTC. Data: `data/kalshi/windows15.csv`.
