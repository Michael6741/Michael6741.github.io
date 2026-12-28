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

- Windows on record: 1322 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.204%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 19:15–19:30 | $48,420.90 | $48,481.52 | +0.125% | UP |
| 12-28 19:00–19:15 | $48,398.12 | $48,420.90 | +0.047% | UP |
| 12-28 18:45–19:00 | $48,488.66 | $48,398.12 | -0.187% | DOWN |
| 12-28 18:30–18:45 | $48,537.30 | $48,488.66 | -0.100% | DOWN |
| 12-28 18:15–18:30 | $48,503.69 | $48,537.30 | +0.069% | UP |
| 12-28 18:00–18:15 | $48,544.87 | $48,503.69 | -0.085% | DOWN |
| 12-28 17:45–18:00 | $48,562.76 | $48,544.87 | -0.037% | DOWN |
| 12-28 17:30–17:45 | $48,577.93 | $48,562.76 | -0.031% | DOWN |

## ETH

- Windows on record: 1322 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 357 up / 315 down (53% up)
- Typical move last 24h: ±0.203%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 19:15–19:30 | $1,540.33 | $1,544.89 | +0.296% | UP |
| 12-28 19:00–19:15 | $1,539.54 | $1,540.33 | +0.051% | UP |
| 12-28 18:45–19:00 | $1,541.37 | $1,539.54 | -0.119% | DOWN |
| 12-28 18:30–18:45 | $1,543.11 | $1,541.37 | -0.113% | DOWN |
| 12-28 18:15–18:30 | $1,541.05 | $1,543.11 | +0.134% | UP |
| 12-28 18:00–18:15 | $1,542.21 | $1,541.05 | -0.075% | DOWN |
| 12-28 17:45–18:00 | $1,543.32 | $1,542.21 | -0.072% | DOWN |
| 12-28 17:30–17:45 | $1,544.67 | $1,543.32 | -0.087% | DOWN |

Updated 2026-12-28 19:34 UTC. Data: `data/kalshi/windows15.csv`.
