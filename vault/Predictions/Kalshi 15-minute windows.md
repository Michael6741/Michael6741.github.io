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

- Windows on record: 1002 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 56 up (YES) / 40 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.264%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 11:15–11:30 | $50,108.57 | $50,184.43 | +0.151% | UP |
| 12-25 11:00–11:15 | $50,409.22 | $50,108.57 | -0.596% | DOWN |
| 12-25 10:45–11:00 | $50,542.88 | $50,409.22 | -0.264% | DOWN |
| 12-25 10:30–10:45 | $50,473.55 | $50,542.88 | +0.137% | UP |
| 12-25 10:15–10:30 | $50,385.14 | $50,473.55 | +0.175% | UP |
| 12-25 10:00–10:15 | $50,329.49 | $50,385.14 | +0.111% | UP |
| 12-25 09:45–10:00 | $50,241.56 | $50,329.49 | +0.175% | UP |
| 12-25 09:30–09:45 | $50,054.21 | $50,241.56 | +0.374% | UP |

## ETH

- Windows on record: 1002 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.240%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 11:15–11:30 | $1,605.53 | $1,604.52 | -0.063% | DOWN |
| 12-25 11:00–11:15 | $1,611.01 | $1,605.53 | -0.340% | DOWN |
| 12-25 10:45–11:00 | $1,617.38 | $1,611.01 | -0.394% | DOWN |
| 12-25 10:30–10:45 | $1,607.32 | $1,617.38 | +0.626% | UP |
| 12-25 10:15–10:30 | $1,597.65 | $1,607.32 | +0.605% | UP |
| 12-25 10:00–10:15 | $1,596.03 | $1,597.65 | +0.102% | UP |
| 12-25 09:45–10:00 | $1,597.69 | $1,596.03 | -0.104% | DOWN |
| 12-25 09:30–09:45 | $1,595.73 | $1,597.69 | +0.123% | UP |

Updated 2026-12-25 11:33 UTC. Data: `data/kalshi/windows15.csv`.
