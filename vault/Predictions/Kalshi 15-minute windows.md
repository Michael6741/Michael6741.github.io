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

- Windows on record: 1134 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.156%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 20:15–20:30 | $49,338.22 | $49,372.53 | +0.070% | UP |
| 12-26 20:00–20:15 | $49,460.62 | $49,338.22 | -0.247% | DOWN |
| 12-26 19:45–20:00 | $49,406.66 | $49,460.62 | +0.109% | UP |
| 12-26 19:30–19:45 | $49,427.25 | $49,406.66 | -0.042% | DOWN |
| 12-26 19:15–19:30 | $49,429.40 | $49,427.25 | -0.004% | DOWN |
| 12-26 19:00–19:15 | $49,582.08 | $49,429.40 | -0.308% | DOWN |
| 12-26 18:45–19:00 | $49,627.17 | $49,582.08 | -0.091% | DOWN |
| 12-26 18:30–18:45 | $49,605.52 | $49,627.17 | +0.044% | UP |

## ETH

- Windows on record: 1134 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 361 up / 311 down (54% up)
- Typical move last 24h: ±0.167%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 20:15–20:30 | $1,574.95 | $1,576.08 | +0.072% | UP |
| 12-26 20:00–20:15 | $1,579.87 | $1,574.95 | -0.311% | DOWN |
| 12-26 19:45–20:00 | $1,577.64 | $1,579.87 | +0.141% | UP |
| 12-26 19:30–19:45 | $1,578.63 | $1,577.64 | -0.063% | DOWN |
| 12-26 19:15–19:30 | $1,577.05 | $1,578.63 | +0.100% | UP |
| 12-26 19:00–19:15 | $1,581.60 | $1,577.05 | -0.288% | DOWN |
| 12-26 18:45–19:00 | $1,582.76 | $1,581.60 | -0.073% | DOWN |
| 12-26 18:30–18:45 | $1,583.49 | $1,582.76 | -0.046% | DOWN |

Updated 2026-12-26 20:34 UTC. Data: `data/kalshi/windows15.csv`.
