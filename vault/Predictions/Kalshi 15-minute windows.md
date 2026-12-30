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

- Windows on record: 1530 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 342 up / 330 down (51% up)
- Typical move last 24h: ±0.217%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 23:15–23:30 | $49,766.77 | $49,748.81 | -0.036% | DOWN |
| 12-30 23:00–23:15 | $49,565.69 | $49,766.77 | +0.406% | UP |
| 12-30 22:45–23:00 | $49,751.57 | $49,565.69 | -0.374% | DOWN |
| 12-30 22:30–22:45 | $49,535.50 | $49,751.57 | +0.436% | UP |
| 12-30 22:15–22:30 | $49,718.45 | $49,535.50 | -0.368% | DOWN |
| 12-30 22:00–22:15 | $48,800.84 | $49,718.45 | +1.880% | UP |
| 12-30 21:45–22:00 | $48,913.60 | $48,800.84 | -0.231% | DOWN |
| 12-30 21:30–21:45 | $48,658.57 | $48,913.60 | +0.524% | UP |

## ETH

- Windows on record: 1530 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.230%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 23:15–23:30 | $1,581.55 | $1,581.23 | -0.020% | DOWN |
| 12-30 23:00–23:15 | $1,578.31 | $1,581.55 | +0.205% | UP |
| 12-30 22:45–23:00 | $1,584.32 | $1,578.31 | -0.379% | DOWN |
| 12-30 22:30–22:45 | $1,584.05 | $1,584.32 | +0.017% | UP |
| 12-30 22:15–22:30 | $1,589.36 | $1,584.05 | -0.334% | DOWN |
| 12-30 22:00–22:15 | $1,566.68 | $1,589.36 | +1.448% | UP |
| 12-30 21:45–22:00 | $1,572.36 | $1,566.68 | -0.361% | DOWN |
| 12-30 21:30–21:45 | $1,562.66 | $1,572.36 | +0.621% | UP |

Updated 2026-12-30 23:33 UTC. Data: `data/kalshi/windows15.csv`.
