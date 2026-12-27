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

- Windows on record: 1190 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.107%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 10:15–10:30 | $49,661.21 | $49,788.55 | +0.256% | UP |
| 12-27 10:00–10:15 | $49,648.14 | $49,661.21 | +0.026% | UP |
| 12-27 09:45–10:00 | $49,740.77 | $49,648.14 | -0.186% | DOWN |
| 12-27 09:30–09:45 | $49,797.71 | $49,740.77 | -0.114% | DOWN |
| 12-27 09:15–09:30 | $49,756.97 | $49,797.71 | +0.082% | UP |
| 12-27 09:00–09:15 | $49,749.81 | $49,756.97 | +0.014% | UP |
| 12-27 08:45–09:00 | $49,765.26 | $49,749.81 | -0.031% | DOWN |
| 12-27 08:30–08:45 | $49,743.46 | $49,765.26 | +0.044% | UP |

## ETH

- Windows on record: 1190 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.119%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 10:15–10:30 | $1,590.51 | $1,593.30 | +0.175% | UP |
| 12-27 10:00–10:15 | $1,592.57 | $1,590.51 | -0.129% | DOWN |
| 12-27 09:45–10:00 | $1,595.19 | $1,592.57 | -0.164% | DOWN |
| 12-27 09:30–09:45 | $1,598.12 | $1,595.19 | -0.183% | DOWN |
| 12-27 09:15–09:30 | $1,596.29 | $1,598.12 | +0.115% | UP |
| 12-27 09:00–09:15 | $1,598.16 | $1,596.29 | -0.117% | DOWN |
| 12-27 08:45–09:00 | $1,597.19 | $1,598.16 | +0.061% | UP |
| 12-27 08:30–08:45 | $1,596.45 | $1,597.19 | +0.046% | UP |

Updated 2026-12-27 10:33 UTC. Data: `data/kalshi/windows15.csv`.
