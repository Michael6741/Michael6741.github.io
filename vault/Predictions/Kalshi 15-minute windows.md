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

- Windows on record: 158 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 72 up / 86 down (46% up)
- Typical move last 24h: ±0.292%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 12:15–12:30 | $44,027.57 | $44,181.76 | +0.350% | UP |
| 12-16 12:00–12:15 | $43,911.60 | $44,027.57 | +0.264% | UP |
| 12-16 11:45–12:00 | $43,872.89 | $43,911.60 | +0.088% | UP |
| 12-16 11:30–11:45 | $43,985.61 | $43,872.89 | -0.256% | DOWN |
| 12-16 11:15–11:30 | $43,766.29 | $43,985.61 | +0.501% | UP |
| 12-16 11:00–11:15 | $43,661.23 | $43,766.29 | +0.241% | UP |
| 12-16 10:45–11:00 | $43,614.24 | $43,661.23 | +0.108% | UP |
| 12-16 10:30–10:45 | $43,740.44 | $43,614.24 | -0.288% | DOWN |

## ETH

- Windows on record: 158 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 76 up / 82 down (48% up)
- Typical move last 24h: ±0.278%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 12:15–12:30 | $1,372.60 | $1,373.61 | +0.074% | UP |
| 12-16 12:00–12:15 | $1,374.02 | $1,372.60 | -0.103% | DOWN |
| 12-16 11:45–12:00 | $1,373.78 | $1,374.02 | +0.018% | UP |
| 12-16 11:30–11:45 | $1,377.66 | $1,373.78 | -0.282% | DOWN |
| 12-16 11:15–11:30 | $1,370.36 | $1,377.66 | +0.533% | UP |
| 12-16 11:00–11:15 | $1,366.15 | $1,370.36 | +0.308% | UP |
| 12-16 10:45–11:00 | $1,363.40 | $1,366.15 | +0.202% | UP |
| 12-16 10:30–10:45 | $1,366.72 | $1,363.40 | -0.243% | DOWN |

Updated 2026-12-16 12:34 UTC. Data: `data/kalshi/windows15.csv`.
