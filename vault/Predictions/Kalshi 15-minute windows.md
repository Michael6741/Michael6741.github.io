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

- Windows on record: 1246 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 348 up / 324 down (52% up)
- Typical move last 24h: ±0.163%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 00:15–00:30 | $49,031.69 | $49,167.24 | +0.277% | UP |
| 12-28 00:00–00:15 | $49,232.26 | $49,031.69 | -0.407% | DOWN |
| 12-27 23:45–00:00 | $49,141.80 | $49,232.26 | +0.184% | UP |
| 12-27 23:30–23:45 | $49,097.17 | $49,141.80 | +0.091% | UP |
| 12-27 23:15–23:30 | $49,180.96 | $49,097.17 | -0.170% | DOWN |
| 12-27 23:00–23:15 | $49,544.61 | $49,180.96 | -0.734% | DOWN |
| 12-27 22:45–23:00 | $49,389.35 | $49,544.61 | +0.314% | UP |
| 12-27 22:30–22:45 | $49,606.59 | $49,389.35 | -0.438% | DOWN |

## ETH

- Windows on record: 1246 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.167%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 00:15–00:30 | $1,572.65 | $1,576.54 | +0.247% | UP |
| 12-28 00:00–00:15 | $1,577.16 | $1,572.65 | -0.286% | DOWN |
| 12-27 23:45–00:00 | $1,573.31 | $1,577.16 | +0.245% | UP |
| 12-27 23:30–23:45 | $1,572.68 | $1,573.31 | +0.040% | UP |
| 12-27 23:15–23:30 | $1,574.85 | $1,572.68 | -0.138% | DOWN |
| 12-27 23:00–23:15 | $1,586.06 | $1,574.85 | -0.707% | DOWN |
| 12-27 22:45–23:00 | $1,579.53 | $1,586.06 | +0.413% | UP |
| 12-27 22:30–22:45 | $1,584.74 | $1,579.53 | -0.329% | DOWN |

Updated 2026-12-28 00:33 UTC. Data: `data/kalshi/windows15.csv`.
