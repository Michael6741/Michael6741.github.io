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

- Windows on record: 362 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 39 up (YES) / 57 down (NO)
- Last 7 days: 167 up / 195 down (46% up)
- Typical move last 24h: ±0.271%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 17:15–17:30 | $45,243.71 | $45,292.22 | +0.107% | UP |
| 12-18 17:00–17:15 | $45,444.87 | $45,243.71 | -0.443% | DOWN |
| 12-18 16:45–17:00 | $45,750.27 | $45,444.87 | -0.667% | DOWN |
| 12-18 16:30–16:45 | $45,649.94 | $45,750.27 | +0.220% | UP |
| 12-18 16:15–16:30 | $45,094.80 | $45,649.94 | +1.231% | UP |
| 12-18 16:00–16:15 | $45,262.76 | $45,094.80 | -0.371% | DOWN |
| 12-18 15:45–16:00 | $44,878.93 | $45,262.76 | +0.855% | UP |
| 12-18 15:30–15:45 | $45,089.43 | $44,878.93 | -0.467% | DOWN |

## ETH

- Windows on record: 362 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 184 up / 178 down (51% up)
- Typical move last 24h: ±0.272%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 17:15–17:30 | $1,488.29 | $1,485.83 | -0.165% | DOWN |
| 12-18 17:00–17:15 | $1,500.29 | $1,488.29 | -0.800% | DOWN |
| 12-18 16:45–17:00 | $1,505.12 | $1,500.29 | -0.321% | DOWN |
| 12-18 16:30–16:45 | $1,499.62 | $1,505.12 | +0.367% | UP |
| 12-18 16:15–16:30 | $1,486.46 | $1,499.62 | +0.885% | UP |
| 12-18 16:00–16:15 | $1,494.55 | $1,486.46 | -0.541% | DOWN |
| 12-18 15:45–16:00 | $1,472.94 | $1,494.55 | +1.467% | UP |
| 12-18 15:30–15:45 | $1,474.19 | $1,472.94 | -0.085% | DOWN |

Updated 2026-12-18 17:33 UTC. Data: `data/kalshi/windows15.csv`.
