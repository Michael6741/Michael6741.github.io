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

- Windows on record: 302 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 142 up / 160 down (47% up)
- Typical move last 24h: ±0.287%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 02:15–02:30 | $44,939.92 | $44,648.11 | -0.649% | DOWN |
| 12-18 02:00–02:15 | $45,158.85 | $44,939.92 | -0.485% | DOWN |
| 12-18 01:45–02:00 | $45,289.81 | $45,158.85 | -0.289% | DOWN |
| 12-18 01:30–01:45 | $45,294.83 | $45,289.81 | -0.011% | DOWN |
| 12-18 01:15–01:30 | $45,181.55 | $45,294.83 | +0.251% | UP |
| 12-18 01:00–01:15 | $45,164.29 | $45,181.55 | +0.038% | UP |
| 12-18 00:45–01:00 | $45,143.90 | $45,164.29 | +0.045% | UP |
| 12-18 00:30–00:45 | $45,249.81 | $45,143.90 | -0.234% | DOWN |

## ETH

- Windows on record: 302 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 155 up / 147 down (51% up)
- Typical move last 24h: ±0.296%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 02:15–02:30 | $1,442.60 | $1,430.95 | -0.808% | DOWN |
| 12-18 02:00–02:15 | $1,447.95 | $1,442.60 | -0.369% | DOWN |
| 12-18 01:45–02:00 | $1,451.51 | $1,447.95 | -0.245% | DOWN |
| 12-18 01:30–01:45 | $1,450.33 | $1,451.51 | +0.081% | UP |
| 12-18 01:15–01:30 | $1,447.80 | $1,450.33 | +0.175% | UP |
| 12-18 01:00–01:15 | $1,449.61 | $1,447.80 | -0.125% | DOWN |
| 12-18 00:45–01:00 | $1,447.32 | $1,449.61 | +0.158% | UP |
| 12-18 00:30–00:45 | $1,450.23 | $1,447.32 | -0.201% | DOWN |

Updated 2026-12-18 02:35 UTC. Data: `data/kalshi/windows15.csv`.
