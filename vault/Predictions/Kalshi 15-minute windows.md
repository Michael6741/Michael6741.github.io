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

- Windows on record: 1266 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.177%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 05:15–05:30 | $48,275.14 | $48,293.76 | +0.039% | UP |
| 12-28 05:00–05:15 | $48,290.14 | $48,275.14 | -0.031% | DOWN |
| 12-28 04:45–05:00 | $48,322.95 | $48,290.14 | -0.068% | DOWN |
| 12-28 04:30–04:45 | $48,276.98 | $48,322.95 | +0.095% | UP |
| 12-28 04:15–04:30 | $48,392.72 | $48,276.98 | -0.239% | DOWN |
| 12-28 04:00–04:15 | $48,558.43 | $48,392.72 | -0.341% | DOWN |
| 12-28 03:45–04:00 | $48,483.20 | $48,558.43 | +0.155% | UP |
| 12-28 03:30–03:45 | $48,498.37 | $48,483.20 | -0.031% | DOWN |

## ETH

- Windows on record: 1266 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 359 up / 313 down (53% up)
- Typical move last 24h: ±0.179%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 05:15–05:30 | $1,554.03 | $1,554.55 | +0.034% | UP |
| 12-28 05:00–05:15 | $1,556.44 | $1,554.03 | -0.155% | DOWN |
| 12-28 04:45–05:00 | $1,556.02 | $1,556.44 | +0.027% | UP |
| 12-28 04:30–04:45 | $1,554.85 | $1,556.02 | +0.075% | UP |
| 12-28 04:15–04:30 | $1,558.72 | $1,554.85 | -0.248% | DOWN |
| 12-28 04:00–04:15 | $1,563.45 | $1,558.72 | -0.302% | DOWN |
| 12-28 03:45–04:00 | $1,560.63 | $1,563.45 | +0.181% | UP |
| 12-28 03:30–03:45 | $1,558.48 | $1,560.63 | +0.138% | UP |

Updated 2026-12-28 05:33 UTC. Data: `data/kalshi/windows15.csv`.
