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

- Windows on record: 100 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 43 up / 57 down (43% up)
- Typical move last 24h: ±0.286%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-15 21:45–22:00 | $45,241.09 | $45,174.15 | -0.148% | DOWN |
| 12-15 21:30–21:45 | $45,204.55 | $45,241.09 | +0.081% | UP |
| 12-15 21:15–21:30 | $45,248.09 | $45,204.55 | -0.096% | DOWN |
| 12-15 21:00–21:15 | $45,329.66 | $45,248.09 | -0.180% | DOWN |
| 12-15 20:45–21:00 | $45,428.04 | $45,329.66 | -0.217% | DOWN |
| 12-15 20:30–20:45 | $45,346.23 | $45,428.04 | +0.180% | UP |
| 12-15 20:15–20:30 | $45,299.12 | $45,346.23 | +0.104% | UP |
| 12-15 20:00–20:15 | $45,371.59 | $45,299.12 | -0.160% | DOWN |

## ETH

- Windows on record: 100 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 47 up / 53 down (47% up)
- Typical move last 24h: ±0.274%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-15 21:45–22:00 | $1,404.78 | $1,397.74 | -0.501% | DOWN |
| 12-15 21:30–21:45 | $1,404.81 | $1,404.78 | -0.002% | DOWN |
| 12-15 21:15–21:30 | $1,401.42 | $1,404.81 | +0.242% | UP |
| 12-15 21:00–21:15 | $1,401.77 | $1,401.42 | -0.025% | DOWN |
| 12-15 20:45–21:00 | $1,406.58 | $1,401.77 | -0.342% | DOWN |
| 12-15 20:30–20:45 | $1,405.16 | $1,406.58 | +0.101% | UP |
| 12-15 20:15–20:30 | $1,404.77 | $1,405.16 | +0.028% | UP |
| 12-15 20:00–20:15 | $1,405.61 | $1,404.77 | -0.060% | DOWN |

Updated 2026-12-15 22:05 UTC. Data: `data/kalshi/windows15.csv`.
