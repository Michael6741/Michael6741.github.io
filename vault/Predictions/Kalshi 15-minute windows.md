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

- Windows on record: 1194 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.097%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 11:15–11:30 | $49,744.87 | $49,715.85 | -0.058% | DOWN |
| 12-27 11:00–11:15 | $49,759.23 | $49,744.87 | -0.029% | DOWN |
| 12-27 10:45–11:00 | $49,749.76 | $49,759.23 | +0.019% | UP |
| 12-27 10:30–10:45 | $49,788.55 | $49,749.76 | -0.078% | DOWN |
| 12-27 10:15–10:30 | $49,661.21 | $49,788.55 | +0.256% | UP |
| 12-27 10:00–10:15 | $49,648.14 | $49,661.21 | +0.026% | UP |
| 12-27 09:45–10:00 | $49,740.77 | $49,648.14 | -0.186% | DOWN |
| 12-27 09:30–09:45 | $49,797.71 | $49,740.77 | -0.114% | DOWN |

## ETH

- Windows on record: 1194 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.111%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-27 11:15–11:30 | $1,591.44 | $1,590.48 | -0.060% | DOWN |
| 12-27 11:00–11:15 | $1,591.39 | $1,591.44 | +0.003% | UP |
| 12-27 10:45–11:00 | $1,591.13 | $1,591.39 | +0.016% | UP |
| 12-27 10:30–10:45 | $1,593.30 | $1,591.13 | -0.136% | DOWN |
| 12-27 10:15–10:30 | $1,590.51 | $1,593.30 | +0.175% | UP |
| 12-27 10:00–10:15 | $1,592.57 | $1,590.51 | -0.129% | DOWN |
| 12-27 09:45–10:00 | $1,595.19 | $1,592.57 | -0.164% | DOWN |
| 12-27 09:30–09:45 | $1,598.12 | $1,595.19 | -0.183% | DOWN |

Updated 2026-12-27 11:33 UTC. Data: `data/kalshi/windows15.csv`.
