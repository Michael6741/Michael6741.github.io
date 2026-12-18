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

- Windows on record: 370 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 41 up (YES) / 55 down (NO)
- Last 7 days: 172 up / 198 down (46% up)
- Typical move last 24h: ±0.267%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 19:15–19:30 | $45,743.11 | $45,725.45 | -0.039% | DOWN |
| 12-18 19:00–19:15 | $45,736.76 | $45,743.11 | +0.014% | UP |
| 12-18 18:45–19:00 | $45,865.30 | $45,736.76 | -0.280% | DOWN |
| 12-18 18:30–18:45 | $45,832.08 | $45,865.30 | +0.072% | UP |
| 12-18 18:15–18:30 | $45,725.25 | $45,832.08 | +0.234% | UP |
| 12-18 18:00–18:15 | $45,627.37 | $45,725.25 | +0.214% | UP |
| 12-18 17:45–18:00 | $45,669.68 | $45,627.37 | -0.093% | DOWN |
| 12-18 17:30–17:45 | $45,292.22 | $45,669.68 | +0.833% | UP |

## ETH

- Windows on record: 370 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 188 up / 182 down (51% up)
- Typical move last 24h: ±0.281%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 19:15–19:30 | $1,498.63 | $1,497.74 | -0.059% | DOWN |
| 12-18 19:00–19:15 | $1,499.60 | $1,498.63 | -0.065% | DOWN |
| 12-18 18:45–19:00 | $1,505.26 | $1,499.60 | -0.376% | DOWN |
| 12-18 18:30–18:45 | $1,502.77 | $1,505.26 | +0.166% | UP |
| 12-18 18:15–18:30 | $1,499.40 | $1,502.77 | +0.225% | UP |
| 12-18 18:00–18:15 | $1,495.35 | $1,499.40 | +0.271% | UP |
| 12-18 17:45–18:00 | $1,498.53 | $1,495.35 | -0.212% | DOWN |
| 12-18 17:30–17:45 | $1,485.83 | $1,498.53 | +0.855% | UP |

Updated 2026-12-18 19:33 UTC. Data: `data/kalshi/windows15.csv`.
