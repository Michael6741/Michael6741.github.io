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

- Windows on record: 394 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 186 up / 208 down (47% up)
- Typical move last 24h: ±0.262%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 01:15–01:30 | $46,274.37 | $46,648.10 | +0.808% | UP |
| 12-19 01:00–01:15 | $46,234.31 | $46,274.37 | +0.087% | UP |
| 12-19 00:45–01:00 | $46,209.66 | $46,234.31 | +0.053% | UP |
| 12-19 00:30–00:45 | $45,742.06 | $46,209.66 | +1.022% | UP |
| 12-19 00:15–00:30 | $45,795.24 | $45,742.06 | -0.116% | DOWN |
| 12-19 00:00–00:15 | $45,709.58 | $45,795.24 | +0.187% | UP |
| 12-18 23:45–00:00 | $45,783.43 | $45,709.58 | -0.161% | DOWN |
| 12-18 23:30–23:45 | $45,692.91 | $45,783.43 | +0.198% | UP |

## ETH

- Windows on record: 394 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 200 up / 194 down (51% up)
- Typical move last 24h: ±0.291%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 01:15–01:30 | $1,545.48 | $1,554.39 | +0.577% | UP |
| 12-19 01:00–01:15 | $1,542.69 | $1,545.48 | +0.181% | UP |
| 12-19 00:45–01:00 | $1,543.69 | $1,542.69 | -0.065% | DOWN |
| 12-19 00:30–00:45 | $1,519.70 | $1,543.69 | +1.579% | UP |
| 12-19 00:15–00:30 | $1,522.38 | $1,519.70 | -0.176% | DOWN |
| 12-19 00:00–00:15 | $1,514.89 | $1,522.38 | +0.494% | UP |
| 12-18 23:45–00:00 | $1,516.94 | $1,514.89 | -0.135% | DOWN |
| 12-18 23:30–23:45 | $1,517.61 | $1,516.94 | -0.044% | DOWN |

Updated 2026-12-19 01:34 UTC. Data: `data/kalshi/windows15.csv`.
