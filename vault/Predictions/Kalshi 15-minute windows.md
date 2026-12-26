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

- Windows on record: 1122 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.151%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 17:15–17:30 | $49,381.30 | $49,374.33 | -0.014% | DOWN |
| 12-26 17:00–17:15 | $49,316.98 | $49,381.30 | +0.130% | UP |
| 12-26 16:45–17:00 | $49,280.74 | $49,316.98 | +0.073% | UP |
| 12-26 16:30–16:45 | $49,284.65 | $49,280.74 | -0.008% | DOWN |
| 12-26 16:15–16:30 | $49,293.68 | $49,284.65 | -0.018% | DOWN |
| 12-26 16:00–16:15 | $49,336.27 | $49,293.68 | -0.086% | DOWN |
| 12-26 15:45–16:00 | $49,324.91 | $49,336.27 | +0.023% | UP |
| 12-26 15:30–15:45 | $49,391.78 | $49,324.91 | -0.135% | DOWN |

## ETH

- Windows on record: 1122 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 360 up / 312 down (54% up)
- Typical move last 24h: ±0.164%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-26 17:15–17:30 | $1,577.31 | $1,578.22 | +0.058% | UP |
| 12-26 17:00–17:15 | $1,575.88 | $1,577.31 | +0.091% | UP |
| 12-26 16:45–17:00 | $1,575.00 | $1,575.88 | +0.056% | UP |
| 12-26 16:30–16:45 | $1,574.47 | $1,575.00 | +0.034% | UP |
| 12-26 16:15–16:30 | $1,572.91 | $1,574.47 | +0.099% | UP |
| 12-26 16:00–16:15 | $1,574.03 | $1,572.91 | -0.071% | DOWN |
| 12-26 15:45–16:00 | $1,573.36 | $1,574.03 | +0.043% | UP |
| 12-26 15:30–15:45 | $1,577.33 | $1,573.36 | -0.252% | DOWN |

Updated 2026-12-26 17:34 UTC. Data: `data/kalshi/windows15.csv`.
