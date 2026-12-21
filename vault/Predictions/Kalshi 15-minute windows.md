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

- Windows on record: 638 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 302 up / 336 down (47% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 14:15–14:30 | $45,035.70 | $44,973.20 | -0.139% | DOWN |
| 12-21 14:00–14:15 | $45,108.44 | $45,035.70 | -0.161% | DOWN |
| 12-21 13:45–14:00 | $45,023.18 | $45,108.44 | +0.189% | UP |
| 12-21 13:30–13:45 | $44,967.19 | $45,023.18 | +0.124% | UP |
| 12-21 13:15–13:30 | $45,071.86 | $44,967.19 | -0.232% | DOWN |
| 12-21 13:00–13:15 | $45,012.40 | $45,071.86 | +0.132% | UP |
| 12-21 12:45–13:00 | $45,099.79 | $45,012.40 | -0.194% | DOWN |
| 12-21 12:30–12:45 | $45,001.54 | $45,099.79 | +0.218% | UP |

## ETH

- Windows on record: 638 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 327 up / 311 down (51% up)
- Typical move last 24h: ±0.206%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 14:15–14:30 | $1,485.72 | $1,481.51 | -0.283% | DOWN |
| 12-21 14:00–14:15 | $1,487.40 | $1,485.72 | -0.113% | DOWN |
| 12-21 13:45–14:00 | $1,482.19 | $1,487.40 | +0.351% | UP |
| 12-21 13:30–13:45 | $1,482.52 | $1,482.19 | -0.022% | DOWN |
| 12-21 13:15–13:30 | $1,487.57 | $1,482.52 | -0.340% | DOWN |
| 12-21 13:00–13:15 | $1,487.04 | $1,487.57 | +0.036% | UP |
| 12-21 12:45–13:00 | $1,490.98 | $1,487.04 | -0.264% | DOWN |
| 12-21 12:30–12:45 | $1,491.63 | $1,490.98 | -0.044% | DOWN |

Updated 2026-12-21 14:36 UTC. Data: `data/kalshi/windows15.csv`.
