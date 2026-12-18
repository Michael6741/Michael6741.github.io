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

- Windows on record: 298 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 142 up / 156 down (48% up)
- Typical move last 24h: ±0.279%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 01:15–01:30 | $45,181.55 | $45,294.83 | +0.251% | UP |
| 12-18 01:00–01:15 | $45,164.29 | $45,181.55 | +0.038% | UP |
| 12-18 00:45–01:00 | $45,143.90 | $45,164.29 | +0.045% | UP |
| 12-18 00:30–00:45 | $45,249.81 | $45,143.90 | -0.234% | DOWN |
| 12-18 00:15–00:30 | $45,228.96 | $45,249.81 | +0.046% | UP |
| 12-18 00:00–00:15 | $44,758.26 | $45,228.96 | +1.052% | UP |
| 12-17 23:45–00:00 | $44,721.87 | $44,758.26 | +0.081% | UP |
| 12-17 23:30–23:45 | $45,169.86 | $44,721.87 | -0.992% | DOWN |

## ETH

- Windows on record: 298 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 154 up / 144 down (52% up)
- Typical move last 24h: ±0.291%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 01:15–01:30 | $1,447.80 | $1,450.33 | +0.175% | UP |
| 12-18 01:00–01:15 | $1,449.61 | $1,447.80 | -0.125% | DOWN |
| 12-18 00:45–01:00 | $1,447.32 | $1,449.61 | +0.158% | UP |
| 12-18 00:30–00:45 | $1,450.23 | $1,447.32 | -0.201% | DOWN |
| 12-18 00:15–00:30 | $1,451.30 | $1,450.23 | -0.074% | DOWN |
| 12-18 00:00–00:15 | $1,435.37 | $1,451.30 | +1.110% | UP |
| 12-17 23:45–00:00 | $1,433.90 | $1,435.37 | +0.102% | UP |
| 12-17 23:30–23:45 | $1,451.16 | $1,433.90 | -1.189% | DOWN |

Updated 2026-12-18 01:31 UTC. Data: `data/kalshi/windows15.csv`.
