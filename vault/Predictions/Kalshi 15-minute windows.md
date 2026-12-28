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

- Windows on record: 1326 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 353 up / 319 down (53% up)
- Typical move last 24h: ±0.200%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 20:15–20:30 | $48,651.29 | $48,694.16 | +0.088% | UP |
| 12-28 20:00–20:15 | $48,541.78 | $48,651.29 | +0.226% | UP |
| 12-28 19:45–20:00 | $48,491.07 | $48,541.78 | +0.105% | UP |
| 12-28 19:30–19:45 | $48,481.52 | $48,491.07 | +0.020% | UP |
| 12-28 19:15–19:30 | $48,420.90 | $48,481.52 | +0.125% | UP |
| 12-28 19:00–19:15 | $48,398.12 | $48,420.90 | +0.047% | UP |
| 12-28 18:45–19:00 | $48,488.66 | $48,398.12 | -0.187% | DOWN |
| 12-28 18:30–18:45 | $48,537.30 | $48,488.66 | -0.100% | DOWN |

## ETH

- Windows on record: 1326 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.203%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 20:15–20:30 | $1,552.02 | $1,554.57 | +0.164% | UP |
| 12-28 20:00–20:15 | $1,548.20 | $1,552.02 | +0.247% | UP |
| 12-28 19:45–20:00 | $1,546.84 | $1,548.20 | +0.088% | UP |
| 12-28 19:30–19:45 | $1,544.89 | $1,546.84 | +0.126% | UP |
| 12-28 19:15–19:30 | $1,540.33 | $1,544.89 | +0.296% | UP |
| 12-28 19:00–19:15 | $1,539.54 | $1,540.33 | +0.051% | UP |
| 12-28 18:45–19:00 | $1,541.37 | $1,539.54 | -0.119% | DOWN |
| 12-28 18:30–18:45 | $1,543.11 | $1,541.37 | -0.113% | DOWN |

Updated 2026-12-28 20:34 UTC. Data: `data/kalshi/windows15.csv`.
