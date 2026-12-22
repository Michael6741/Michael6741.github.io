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

- Windows on record: 726 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 327 up / 345 down (49% up)
- Typical move last 24h: ±0.208%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 12:15–12:30 | $45,350.00 | $45,434.58 | +0.186% | UP |
| 12-22 12:00–12:15 | $45,211.77 | $45,350.00 | +0.306% | UP |
| 12-22 11:45–12:00 | $45,410.79 | $45,211.77 | -0.438% | DOWN |
| 12-22 11:30–11:45 | $45,472.35 | $45,410.79 | -0.135% | DOWN |
| 12-22 11:15–11:30 | $45,526.51 | $45,472.35 | -0.119% | DOWN |
| 12-22 11:00–11:15 | $45,557.18 | $45,526.51 | -0.067% | DOWN |
| 12-22 10:45–11:00 | $45,553.39 | $45,557.18 | +0.008% | UP |
| 12-22 10:30–10:45 | $45,393.27 | $45,553.39 | +0.353% | UP |

## ETH

- Windows on record: 726 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.247%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 12:15–12:30 | $1,471.13 | $1,469.69 | -0.098% | DOWN |
| 12-22 12:00–12:15 | $1,466.22 | $1,471.13 | +0.335% | UP |
| 12-22 11:45–12:00 | $1,472.83 | $1,466.22 | -0.449% | DOWN |
| 12-22 11:30–11:45 | $1,473.41 | $1,472.83 | -0.039% | DOWN |
| 12-22 11:15–11:30 | $1,475.05 | $1,473.41 | -0.111% | DOWN |
| 12-22 11:00–11:15 | $1,477.24 | $1,475.05 | -0.148% | DOWN |
| 12-22 10:45–11:00 | $1,475.75 | $1,477.24 | +0.101% | UP |
| 12-22 10:30–10:45 | $1,470.74 | $1,475.75 | +0.341% | UP |

Updated 2026-12-22 12:34 UTC. Data: `data/kalshi/windows15.csv`.
