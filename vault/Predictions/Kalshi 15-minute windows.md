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

- Windows on record: 366 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 40 up (YES) / 56 down (NO)
- Last 7 days: 170 up / 196 down (46% up)
- Typical move last 24h: ±0.274%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 18:15–18:30 | $45,725.25 | $45,832.08 | +0.234% | UP |
| 12-18 18:00–18:15 | $45,627.37 | $45,725.25 | +0.214% | UP |
| 12-18 17:45–18:00 | $45,669.68 | $45,627.37 | -0.093% | DOWN |
| 12-18 17:30–17:45 | $45,292.22 | $45,669.68 | +0.833% | UP |
| 12-18 17:15–17:30 | $45,243.71 | $45,292.22 | +0.107% | UP |
| 12-18 17:00–17:15 | $45,444.87 | $45,243.71 | -0.443% | DOWN |
| 12-18 16:45–17:00 | $45,750.27 | $45,444.87 | -0.667% | DOWN |
| 12-18 16:30–16:45 | $45,649.94 | $45,750.27 | +0.220% | UP |

## ETH

- Windows on record: 366 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 187 up / 179 down (51% up)
- Typical move last 24h: ±0.280%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 18:15–18:30 | $1,499.40 | $1,502.77 | +0.225% | UP |
| 12-18 18:00–18:15 | $1,495.35 | $1,499.40 | +0.271% | UP |
| 12-18 17:45–18:00 | $1,498.53 | $1,495.35 | -0.212% | DOWN |
| 12-18 17:30–17:45 | $1,485.83 | $1,498.53 | +0.855% | UP |
| 12-18 17:15–17:30 | $1,488.29 | $1,485.83 | -0.165% | DOWN |
| 12-18 17:00–17:15 | $1,500.29 | $1,488.29 | -0.800% | DOWN |
| 12-18 16:45–17:00 | $1,505.12 | $1,500.29 | -0.321% | DOWN |
| 12-18 16:30–16:45 | $1,499.62 | $1,505.12 | +0.367% | UP |

Updated 2026-12-18 18:33 UTC. Data: `data/kalshi/windows15.csv`.
