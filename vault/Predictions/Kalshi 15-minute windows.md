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

- Windows on record: 1105 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.170%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 13:00–13:15 | $49,209.36 | $49,353.13 | +0.292% | UP |
| 12-26 12:45–13:00 | $49,211.39 | $49,209.36 | -0.004% | DOWN |
| 12-26 12:30–12:45 | $49,217.08 | $49,211.39 | -0.012% | DOWN |
| 12-26 12:15–12:30 | $49,193.74 | $49,217.08 | +0.047% | UP |
| 12-26 12:00–12:15 | $49,242.70 | $49,193.74 | -0.099% | DOWN |
| 12-26 11:45–12:00 | $49,211.78 | $49,242.70 | +0.063% | UP |
| 12-26 11:30–11:45 | $49,225.48 | $49,211.78 | -0.028% | DOWN |
| 12-26 11:15–11:30 | $49,333.09 | $49,225.48 | -0.218% | DOWN |

## ETH

- Windows on record: 1105 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.193%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 13:00–13:15 | $1,572.16 | $1,577.91 | +0.366% | UP |
| 12-26 12:45–13:00 | $1,571.02 | $1,572.16 | +0.073% | UP |
| 12-26 12:30–12:45 | $1,572.22 | $1,571.02 | -0.076% | DOWN |
| 12-26 12:15–12:30 | $1,572.49 | $1,572.22 | -0.017% | DOWN |
| 12-26 12:00–12:15 | $1,572.49 | $1,572.49 | +0.000% | UP |
| 12-26 11:45–12:00 | $1,571.48 | $1,572.49 | +0.064% | UP |
| 12-26 11:30–11:45 | $1,571.19 | $1,571.48 | +0.018% | UP |
| 12-26 11:15–11:30 | $1,574.46 | $1,571.19 | -0.208% | DOWN |

Updated 2026-12-26 13:15 UTC. Data: `data/kalshi/windows15.csv`.
