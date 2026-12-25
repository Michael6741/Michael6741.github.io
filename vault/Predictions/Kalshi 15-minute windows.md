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

- Windows on record: 1018 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.250%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 15:15–15:30 | $49,198.49 | $49,288.97 | +0.184% | UP |
| 12-25 15:00–15:15 | $49,432.48 | $49,198.49 | -0.473% | DOWN |
| 12-25 14:45–15:00 | $49,519.02 | $49,432.48 | -0.175% | DOWN |
| 12-25 14:30–14:45 | $49,606.52 | $49,519.02 | -0.176% | DOWN |
| 12-25 14:15–14:30 | $49,815.18 | $49,606.52 | -0.419% | DOWN |
| 12-25 14:00–14:15 | $49,704.94 | $49,815.18 | +0.222% | UP |
| 12-25 13:45–14:00 | $49,575.25 | $49,704.94 | +0.262% | UP |
| 12-25 13:30–13:45 | $49,552.40 | $49,575.25 | +0.046% | UP |

## ETH

- Windows on record: 1018 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.243%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 15:15–15:30 | $1,565.87 | $1,568.57 | +0.172% | UP |
| 12-25 15:00–15:15 | $1,574.27 | $1,565.87 | -0.534% | DOWN |
| 12-25 14:45–15:00 | $1,579.70 | $1,574.27 | -0.344% | DOWN |
| 12-25 14:30–14:45 | $1,585.99 | $1,579.70 | -0.397% | DOWN |
| 12-25 14:15–14:30 | $1,591.76 | $1,585.99 | -0.362% | DOWN |
| 12-25 14:00–14:15 | $1,587.52 | $1,591.76 | +0.267% | UP |
| 12-25 13:45–14:00 | $1,583.09 | $1,587.52 | +0.280% | UP |
| 12-25 13:30–13:45 | $1,584.86 | $1,583.09 | -0.112% | DOWN |

Updated 2026-12-25 15:34 UTC. Data: `data/kalshi/windows15.csv`.
