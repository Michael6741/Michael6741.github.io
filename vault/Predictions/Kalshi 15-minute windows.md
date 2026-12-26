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

- Windows on record: 1102 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.181%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 12:15–12:30 | $49,193.74 | $49,217.08 | +0.047% | UP |
| 12-26 12:00–12:15 | $49,242.70 | $49,193.74 | -0.099% | DOWN |
| 12-26 11:45–12:00 | $49,211.78 | $49,242.70 | +0.063% | UP |
| 12-26 11:30–11:45 | $49,225.48 | $49,211.78 | -0.028% | DOWN |
| 12-26 11:15–11:30 | $49,333.09 | $49,225.48 | -0.218% | DOWN |
| 12-26 11:00–11:15 | $49,357.58 | $49,333.09 | -0.050% | DOWN |
| 12-26 10:45–11:00 | $48,992.34 | $49,357.58 | +0.746% | UP |
| 12-26 10:30–10:45 | $48,896.89 | $48,992.34 | +0.195% | UP |

## ETH

- Windows on record: 1102 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.203%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 12:15–12:30 | $1,572.49 | $1,572.22 | -0.017% | DOWN |
| 12-26 12:00–12:15 | $1,572.49 | $1,572.49 | +0.000% | UP |
| 12-26 11:45–12:00 | $1,571.48 | $1,572.49 | +0.064% | UP |
| 12-26 11:30–11:45 | $1,571.19 | $1,571.48 | +0.018% | UP |
| 12-26 11:15–11:30 | $1,574.46 | $1,571.19 | -0.208% | DOWN |
| 12-26 11:00–11:15 | $1,574.01 | $1,574.46 | +0.029% | UP |
| 12-26 10:45–11:00 | $1,565.41 | $1,574.01 | +0.549% | UP |
| 12-26 10:30–10:45 | $1,562.88 | $1,565.41 | +0.162% | UP |

Updated 2026-12-26 12:34 UTC. Data: `data/kalshi/windows15.csv`.
