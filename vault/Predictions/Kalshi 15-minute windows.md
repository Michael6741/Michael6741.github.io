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

- Windows on record: 1142 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 342 up / 330 down (51% up)
- Typical move last 24h: ±0.144%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 22:15–22:30 | $49,228.15 | $49,103.25 | -0.254% | DOWN |
| 12-26 22:00–22:15 | $49,183.34 | $49,228.15 | +0.091% | UP |
| 12-26 21:45–22:00 | $49,161.67 | $49,183.34 | +0.044% | UP |
| 12-26 21:30–21:45 | $49,169.34 | $49,161.67 | -0.016% | DOWN |
| 12-26 21:15–21:30 | $49,364.80 | $49,169.34 | -0.396% | DOWN |
| 12-26 21:00–21:15 | $49,393.77 | $49,364.80 | -0.059% | DOWN |
| 12-26 20:45–21:00 | $49,404.70 | $49,393.77 | -0.022% | DOWN |
| 12-26 20:30–20:45 | $49,372.53 | $49,404.70 | +0.065% | UP |

## ETH

- Windows on record: 1142 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.154%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 22:15–22:30 | $1,574.03 | $1,570.66 | -0.214% | DOWN |
| 12-26 22:00–22:15 | $1,572.29 | $1,574.03 | +0.111% | UP |
| 12-26 21:45–22:00 | $1,570.90 | $1,572.29 | +0.088% | UP |
| 12-26 21:30–21:45 | $1,568.56 | $1,570.90 | +0.149% | UP |
| 12-26 21:15–21:30 | $1,575.92 | $1,568.56 | -0.467% | DOWN |
| 12-26 21:00–21:15 | $1,578.47 | $1,575.92 | -0.162% | DOWN |
| 12-26 20:45–21:00 | $1,578.97 | $1,578.47 | -0.032% | DOWN |
| 12-26 20:30–20:45 | $1,576.08 | $1,578.97 | +0.183% | UP |

Updated 2026-12-26 22:34 UTC. Data: `data/kalshi/windows15.csv`.
