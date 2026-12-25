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

- Windows on record: 1022 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.244%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 16:15–16:30 | $49,397.21 | $49,392.97 | -0.009% | DOWN |
| 12-25 16:00–16:15 | $49,431.05 | $49,397.21 | -0.069% | DOWN |
| 12-25 15:45–16:00 | $49,215.51 | $49,431.05 | +0.438% | UP |
| 12-25 15:30–15:45 | $49,288.97 | $49,215.51 | -0.149% | DOWN |
| 12-25 15:15–15:30 | $49,198.49 | $49,288.97 | +0.184% | UP |
| 12-25 15:00–15:15 | $49,432.48 | $49,198.49 | -0.473% | DOWN |
| 12-25 14:45–15:00 | $49,519.02 | $49,432.48 | -0.175% | DOWN |
| 12-25 14:30–14:45 | $49,606.52 | $49,519.02 | -0.176% | DOWN |

## ETH

- Windows on record: 1022 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.238%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 16:15–16:30 | $1,573.41 | $1,575.38 | +0.125% | UP |
| 12-25 16:00–16:15 | $1,573.16 | $1,573.41 | +0.016% | UP |
| 12-25 15:45–16:00 | $1,565.73 | $1,573.16 | +0.474% | UP |
| 12-25 15:30–15:45 | $1,568.57 | $1,565.73 | -0.181% | DOWN |
| 12-25 15:15–15:30 | $1,565.87 | $1,568.57 | +0.172% | UP |
| 12-25 15:00–15:15 | $1,574.27 | $1,565.87 | -0.534% | DOWN |
| 12-25 14:45–15:00 | $1,579.70 | $1,574.27 | -0.344% | DOWN |
| 12-25 14:30–14:45 | $1,585.99 | $1,579.70 | -0.397% | DOWN |

Updated 2026-12-25 16:33 UTC. Data: `data/kalshi/windows15.csv`.
