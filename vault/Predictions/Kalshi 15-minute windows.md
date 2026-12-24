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

- Windows on record: 914 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 336 up / 336 down (50% up)
- Typical move last 24h: ±0.152%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 13:15–13:30 | $48,493.61 | $48,590.74 | +0.200% | UP |
| 12-24 13:00–13:15 | $48,456.28 | $48,493.61 | +0.077% | UP |
| 12-24 12:45–13:00 | $48,442.01 | $48,456.28 | +0.029% | UP |
| 12-24 12:30–12:45 | $48,332.10 | $48,442.01 | +0.227% | UP |
| 12-24 12:15–12:30 | $48,255.97 | $48,332.10 | +0.158% | UP |
| 12-24 12:00–12:15 | $48,267.62 | $48,255.97 | -0.024% | DOWN |
| 12-24 11:45–12:00 | $48,270.48 | $48,267.62 | -0.006% | DOWN |
| 12-24 11:30–11:45 | $48,191.35 | $48,270.48 | +0.164% | UP |

## ETH

- Windows on record: 914 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 55 up (YES) / 41 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.182%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 13:15–13:30 | $1,566.70 | $1,568.13 | +0.091% | UP |
| 12-24 13:00–13:15 | $1,568.17 | $1,566.70 | -0.094% | DOWN |
| 12-24 12:45–13:00 | $1,566.23 | $1,568.17 | +0.124% | UP |
| 12-24 12:30–12:45 | $1,563.77 | $1,566.23 | +0.157% | UP |
| 12-24 12:15–12:30 | $1,562.50 | $1,563.77 | +0.081% | UP |
| 12-24 12:00–12:15 | $1,562.19 | $1,562.50 | +0.020% | UP |
| 12-24 11:45–12:00 | $1,561.31 | $1,562.19 | +0.056% | UP |
| 12-24 11:30–11:45 | $1,561.34 | $1,561.31 | -0.002% | DOWN |

Updated 2026-12-24 13:34 UTC. Data: `data/kalshi/windows15.csv`.
