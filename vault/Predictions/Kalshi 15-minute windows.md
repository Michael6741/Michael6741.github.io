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

- Windows on record: 306 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 143 up / 163 down (47% up)
- Typical move last 24h: ±0.283%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 03:15–03:30 | $44,440.52 | $44,429.02 | -0.026% | DOWN |
| 12-18 03:00–03:15 | $44,475.55 | $44,440.52 | -0.079% | DOWN |
| 12-18 02:45–03:00 | $44,307.40 | $44,475.55 | +0.380% | UP |
| 12-18 02:30–02:45 | $44,648.11 | $44,307.40 | -0.763% | DOWN |
| 12-18 02:15–02:30 | $44,939.92 | $44,648.11 | -0.649% | DOWN |
| 12-18 02:00–02:15 | $45,158.85 | $44,939.92 | -0.485% | DOWN |
| 12-18 01:45–02:00 | $45,289.81 | $45,158.85 | -0.289% | DOWN |
| 12-18 01:30–01:45 | $45,294.83 | $45,289.81 | -0.011% | DOWN |

## ETH

- Windows on record: 306 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 157 up / 149 down (51% up)
- Typical move last 24h: ±0.299%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 03:15–03:30 | $1,418.12 | $1,421.36 | +0.229% | UP |
| 12-18 03:00–03:15 | $1,420.91 | $1,418.12 | -0.196% | DOWN |
| 12-18 02:45–03:00 | $1,415.15 | $1,420.91 | +0.407% | UP |
| 12-18 02:30–02:45 | $1,430.95 | $1,415.15 | -1.104% | DOWN |
| 12-18 02:15–02:30 | $1,442.60 | $1,430.95 | -0.808% | DOWN |
| 12-18 02:00–02:15 | $1,447.95 | $1,442.60 | -0.369% | DOWN |
| 12-18 01:45–02:00 | $1,451.51 | $1,447.95 | -0.245% | DOWN |
| 12-18 01:30–01:45 | $1,450.33 | $1,451.51 | +0.081% | UP |

Updated 2026-12-18 03:34 UTC. Data: `data/kalshi/windows15.csv`.
