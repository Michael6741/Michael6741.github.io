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

- Windows on record: 1262 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.177%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 04:15–04:30 | $48,392.72 | $48,276.98 | -0.239% | DOWN |
| 12-28 04:00–04:15 | $48,558.43 | $48,392.72 | -0.341% | DOWN |
| 12-28 03:45–04:00 | $48,483.20 | $48,558.43 | +0.155% | UP |
| 12-28 03:30–03:45 | $48,498.37 | $48,483.20 | -0.031% | DOWN |
| 12-28 03:15–03:30 | $48,493.20 | $48,498.37 | +0.011% | UP |
| 12-28 03:00–03:15 | $48,469.63 | $48,493.20 | +0.049% | UP |
| 12-28 02:45–03:00 | $48,628.58 | $48,469.63 | -0.327% | DOWN |
| 12-28 02:30–02:45 | $48,716.71 | $48,628.58 | -0.181% | DOWN |

## ETH

- Windows on record: 1262 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 358 up / 314 down (53% up)
- Typical move last 24h: ±0.178%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-28 04:15–04:30 | $1,558.72 | $1,554.85 | -0.248% | DOWN |
| 12-28 04:00–04:15 | $1,563.45 | $1,558.72 | -0.302% | DOWN |
| 12-28 03:45–04:00 | $1,560.63 | $1,563.45 | +0.181% | UP |
| 12-28 03:30–03:45 | $1,558.48 | $1,560.63 | +0.138% | UP |
| 12-28 03:15–03:30 | $1,558.50 | $1,558.48 | -0.001% | DOWN |
| 12-28 03:00–03:15 | $1,557.37 | $1,558.50 | +0.073% | UP |
| 12-28 02:45–03:00 | $1,560.07 | $1,557.37 | -0.173% | DOWN |
| 12-28 02:30–02:45 | $1,563.41 | $1,560.07 | -0.214% | DOWN |

Updated 2026-12-28 04:33 UTC. Data: `data/kalshi/windows15.csv`.
