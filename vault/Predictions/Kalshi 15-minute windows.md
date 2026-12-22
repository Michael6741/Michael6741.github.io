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

- Windows on record: 730 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 326 up / 346 down (49% up)
- Typical move last 24h: ±0.207%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 13:15–13:30 | $45,166.10 | $45,200.31 | +0.076% | UP |
| 12-22 13:00–13:15 | $45,180.59 | $45,166.10 | -0.032% | DOWN |
| 12-22 12:45–13:00 | $45,285.41 | $45,180.59 | -0.232% | DOWN |
| 12-22 12:30–12:45 | $45,434.58 | $45,285.41 | -0.328% | DOWN |
| 12-22 12:15–12:30 | $45,350.00 | $45,434.58 | +0.186% | UP |
| 12-22 12:00–12:15 | $45,211.77 | $45,350.00 | +0.306% | UP |
| 12-22 11:45–12:00 | $45,410.79 | $45,211.77 | -0.438% | DOWN |
| 12-22 11:30–11:45 | $45,472.35 | $45,410.79 | -0.135% | DOWN |

## ETH

- Windows on record: 730 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.248%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 13:15–13:30 | $1,463.21 | $1,467.76 | +0.311% | UP |
| 12-22 13:00–13:15 | $1,463.99 | $1,463.21 | -0.053% | DOWN |
| 12-22 12:45–13:00 | $1,465.74 | $1,463.99 | -0.119% | DOWN |
| 12-22 12:30–12:45 | $1,469.69 | $1,465.74 | -0.269% | DOWN |
| 12-22 12:15–12:30 | $1,471.13 | $1,469.69 | -0.098% | DOWN |
| 12-22 12:00–12:15 | $1,466.22 | $1,471.13 | +0.335% | UP |
| 12-22 11:45–12:00 | $1,472.83 | $1,466.22 | -0.449% | DOWN |
| 12-22 11:30–11:45 | $1,473.41 | $1,472.83 | -0.039% | DOWN |

Updated 2026-12-22 13:34 UTC. Data: `data/kalshi/windows15.csv`.
