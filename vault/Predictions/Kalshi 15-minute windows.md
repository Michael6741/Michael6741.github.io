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

- Windows on record: 450 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 214 up / 236 down (48% up)
- Typical move last 24h: ±0.217%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 15:15–15:30 | $47,283.04 | $47,353.51 | +0.149% | UP |
| 12-19 15:00–15:15 | $47,267.89 | $47,283.04 | +0.032% | UP |
| 12-19 14:45–15:00 | $47,333.77 | $47,267.89 | -0.139% | DOWN |
| 12-19 14:30–14:45 | $47,226.81 | $47,333.77 | +0.227% | UP |
| 12-19 14:15–14:30 | $47,253.59 | $47,226.81 | -0.057% | DOWN |
| 12-19 14:00–14:15 | $47,264.61 | $47,253.59 | -0.023% | DOWN |
| 12-19 13:45–14:00 | $47,191.54 | $47,264.61 | +0.155% | UP |
| 12-19 13:30–13:45 | $47,259.50 | $47,191.54 | -0.144% | DOWN |

## ETH

- Windows on record: 450 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 230 up / 220 down (51% up)
- Typical move last 24h: ±0.268%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 15:15–15:30 | $1,563.14 | $1,564.87 | +0.111% | UP |
| 12-19 15:00–15:15 | $1,559.59 | $1,563.14 | +0.228% | UP |
| 12-19 14:45–15:00 | $1,562.04 | $1,559.59 | -0.157% | DOWN |
| 12-19 14:30–14:45 | $1,561.47 | $1,562.04 | +0.036% | UP |
| 12-19 14:15–14:30 | $1,562.26 | $1,561.47 | -0.051% | DOWN |
| 12-19 14:00–14:15 | $1,562.16 | $1,562.26 | +0.006% | UP |
| 12-19 13:45–14:00 | $1,558.22 | $1,562.16 | +0.253% | UP |
| 12-19 13:30–13:45 | $1,559.80 | $1,558.22 | -0.101% | DOWN |

Updated 2026-12-19 15:33 UTC. Data: `data/kalshi/windows15.csv`.
