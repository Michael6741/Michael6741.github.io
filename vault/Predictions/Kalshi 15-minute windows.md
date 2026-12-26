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

- Windows on record: 1146 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 343 up / 329 down (51% up)
- Typical move last 24h: ±0.142%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 23:15–23:30 | $49,201.42 | $49,264.03 | +0.127% | UP |
| 12-26 23:00–23:15 | $49,214.24 | $49,201.42 | -0.026% | DOWN |
| 12-26 22:45–23:00 | $49,138.04 | $49,214.24 | +0.155% | UP |
| 12-26 22:30–22:45 | $49,103.25 | $49,138.04 | +0.071% | UP |
| 12-26 22:15–22:30 | $49,228.15 | $49,103.25 | -0.254% | DOWN |
| 12-26 22:00–22:15 | $49,183.34 | $49,228.15 | +0.091% | UP |
| 12-26 21:45–22:00 | $49,161.67 | $49,183.34 | +0.044% | UP |
| 12-26 21:30–21:45 | $49,169.34 | $49,161.67 | -0.016% | DOWN |

## ETH

- Windows on record: 1146 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.150%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 23:15–23:30 | $1,573.50 | $1,576.59 | +0.196% | UP |
| 12-26 23:00–23:15 | $1,574.77 | $1,573.50 | -0.081% | DOWN |
| 12-26 22:45–23:00 | $1,571.52 | $1,574.77 | +0.207% | UP |
| 12-26 22:30–22:45 | $1,570.66 | $1,571.52 | +0.055% | UP |
| 12-26 22:15–22:30 | $1,574.03 | $1,570.66 | -0.214% | DOWN |
| 12-26 22:00–22:15 | $1,572.29 | $1,574.03 | +0.111% | UP |
| 12-26 21:45–22:00 | $1,570.90 | $1,572.29 | +0.088% | UP |
| 12-26 21:30–21:45 | $1,568.56 | $1,570.90 | +0.149% | UP |

Updated 2026-12-26 23:34 UTC. Data: `data/kalshi/windows15.csv`.
