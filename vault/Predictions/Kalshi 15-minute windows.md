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

- Windows on record: 1586 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.269%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 15:15–15:30 | $50,396.86 | $50,431.19 | +0.068% | UP |
| 12-31 15:00–15:15 | $50,633.05 | $50,396.86 | -0.467% | DOWN |
| 12-31 14:45–15:00 | $50,904.32 | $50,633.05 | -0.533% | DOWN |
| 12-31 14:30–14:45 | $50,702.97 | $50,904.32 | +0.397% | UP |
| 12-31 14:15–14:30 | $50,949.47 | $50,702.97 | -0.484% | DOWN |
| 12-31 14:00–14:15 | $50,902.85 | $50,949.47 | +0.092% | UP |
| 12-31 13:45–14:00 | $50,809.76 | $50,902.85 | +0.183% | UP |
| 12-31 13:30–13:45 | $50,835.53 | $50,809.76 | -0.051% | DOWN |

## ETH

- Windows on record: 1586 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.262%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 15:15–15:30 | $1,626.85 | $1,630.24 | +0.208% | UP |
| 12-31 15:00–15:15 | $1,631.84 | $1,626.85 | -0.306% | DOWN |
| 12-31 14:45–15:00 | $1,641.45 | $1,631.84 | -0.586% | DOWN |
| 12-31 14:30–14:45 | $1,640.02 | $1,641.45 | +0.087% | UP |
| 12-31 14:15–14:30 | $1,643.70 | $1,640.02 | -0.224% | DOWN |
| 12-31 14:00–14:15 | $1,639.12 | $1,643.70 | +0.279% | UP |
| 12-31 13:45–14:00 | $1,634.64 | $1,639.12 | +0.274% | UP |
| 12-31 13:30–13:45 | $1,633.77 | $1,634.64 | +0.053% | UP |

Updated 2026-12-31 15:33 UTC. Data: `data/kalshi/windows15.csv`.
