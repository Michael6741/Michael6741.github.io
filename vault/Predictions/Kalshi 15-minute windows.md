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

- Windows on record: 390 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 182 up / 208 down (47% up)
- Typical move last 24h: ±0.248%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 00:15–00:30 | $45,795.24 | $45,742.06 | -0.116% | DOWN |
| 12-19 00:00–00:15 | $45,709.58 | $45,795.24 | +0.187% | UP |
| 12-18 23:45–00:00 | $45,783.43 | $45,709.58 | -0.161% | DOWN |
| 12-18 23:30–23:45 | $45,692.91 | $45,783.43 | +0.198% | UP |
| 12-18 23:15–23:30 | $45,684.62 | $45,692.91 | +0.018% | UP |
| 12-18 23:00–23:15 | $45,689.07 | $45,684.62 | -0.010% | DOWN |
| 12-18 22:45–23:00 | $45,866.76 | $45,689.07 | -0.387% | DOWN |
| 12-18 22:30–22:45 | $45,750.27 | $45,866.76 | +0.255% | UP |

## ETH

- Windows on record: 390 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 197 up / 193 down (51% up)
- Typical move last 24h: ±0.273%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 00:15–00:30 | $1,522.38 | $1,519.70 | -0.176% | DOWN |
| 12-19 00:00–00:15 | $1,514.89 | $1,522.38 | +0.494% | UP |
| 12-18 23:45–00:00 | $1,516.94 | $1,514.89 | -0.135% | DOWN |
| 12-18 23:30–23:45 | $1,517.61 | $1,516.94 | -0.044% | DOWN |
| 12-18 23:15–23:30 | $1,517.09 | $1,517.61 | +0.034% | UP |
| 12-18 23:00–23:15 | $1,519.27 | $1,517.09 | -0.143% | DOWN |
| 12-18 22:45–23:00 | $1,522.64 | $1,519.27 | -0.221% | DOWN |
| 12-18 22:30–22:45 | $1,515.34 | $1,522.64 | +0.482% | UP |

Updated 2026-12-19 00:33 UTC. Data: `data/kalshi/windows15.csv`.
