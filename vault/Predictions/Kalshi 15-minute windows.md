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

- Windows on record: 694 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 323 up / 349 down (48% up)
- Typical move last 24h: ±0.188%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 04:15–04:30 | $45,839.23 | $45,677.55 | -0.353% | DOWN |
| 12-22 04:00–04:15 | $45,761.22 | $45,839.23 | +0.171% | UP |
| 12-22 03:45–04:00 | $45,666.16 | $45,761.22 | +0.208% | UP |
| 12-22 03:30–03:45 | $45,609.56 | $45,666.16 | +0.124% | UP |
| 12-22 03:15–03:30 | $45,681.18 | $45,609.56 | -0.157% | DOWN |
| 12-22 03:00–03:15 | $45,417.63 | $45,681.18 | +0.580% | UP |
| 12-22 02:45–03:00 | $45,515.71 | $45,417.63 | -0.215% | DOWN |
| 12-22 02:30–02:45 | $45,287.93 | $45,515.71 | +0.503% | UP |

## ETH

- Windows on record: 694 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.216%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-22 04:15–04:30 | $1,506.12 | $1,499.88 | -0.414% | DOWN |
| 12-22 04:00–04:15 | $1,506.29 | $1,506.12 | -0.011% | DOWN |
| 12-22 03:45–04:00 | $1,504.52 | $1,506.29 | +0.118% | UP |
| 12-22 03:30–03:45 | $1,505.39 | $1,504.52 | -0.058% | DOWN |
| 12-22 03:15–03:30 | $1,511.38 | $1,505.39 | -0.396% | DOWN |
| 12-22 03:00–03:15 | $1,501.93 | $1,511.38 | +0.629% | UP |
| 12-22 02:45–03:00 | $1,504.47 | $1,501.93 | -0.169% | DOWN |
| 12-22 02:30–02:45 | $1,494.06 | $1,504.47 | +0.697% | UP |

Updated 2026-12-22 04:33 UTC. Data: `data/kalshi/windows15.csv`.
