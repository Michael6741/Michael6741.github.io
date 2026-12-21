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

- Windows on record: 634 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 41 up (YES) / 55 down (NO)
- Last 7 days: 300 up / 334 down (47% up)
- Typical move last 24h: ±0.194%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 13:15–13:30 | $45,071.86 | $44,967.19 | -0.232% | DOWN |
| 12-21 13:00–13:15 | $45,012.40 | $45,071.86 | +0.132% | UP |
| 12-21 12:45–13:00 | $45,099.79 | $45,012.40 | -0.194% | DOWN |
| 12-21 12:30–12:45 | $45,001.54 | $45,099.79 | +0.218% | UP |
| 12-21 12:15–12:30 | $44,970.50 | $45,001.54 | +0.069% | UP |
| 12-21 12:00–12:15 | $45,119.09 | $44,970.50 | -0.329% | DOWN |
| 12-21 11:45–12:00 | $45,102.89 | $45,119.09 | +0.036% | UP |
| 12-21 11:30–11:45 | $45,071.05 | $45,102.89 | +0.071% | UP |

## ETH

- Windows on record: 634 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 326 up / 308 down (51% up)
- Typical move last 24h: ±0.220%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 13:15–13:30 | $1,487.57 | $1,482.52 | -0.340% | DOWN |
| 12-21 13:00–13:15 | $1,487.04 | $1,487.57 | +0.036% | UP |
| 12-21 12:45–13:00 | $1,490.98 | $1,487.04 | -0.264% | DOWN |
| 12-21 12:30–12:45 | $1,491.63 | $1,490.98 | -0.044% | DOWN |
| 12-21 12:15–12:30 | $1,489.25 | $1,491.63 | +0.160% | UP |
| 12-21 12:00–12:15 | $1,495.63 | $1,489.25 | -0.427% | DOWN |
| 12-21 11:45–12:00 | $1,493.41 | $1,495.63 | +0.149% | UP |
| 12-21 11:30–11:45 | $1,493.37 | $1,493.41 | +0.003% | UP |

Updated 2026-12-21 13:33 UTC. Data: `data/kalshi/windows15.csv`.
