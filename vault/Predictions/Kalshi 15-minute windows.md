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

- Windows on record: 646 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 307 up / 339 down (48% up)
- Typical move last 24h: ±0.197%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 16:15–16:30 | $45,145.04 | $45,111.19 | -0.075% | DOWN |
| 12-21 16:00–16:15 | $45,144.39 | $45,145.04 | +0.001% | UP |
| 12-21 15:45–16:00 | $45,080.47 | $45,144.39 | +0.142% | UP |
| 12-21 15:30–15:45 | $45,000.31 | $45,080.47 | +0.178% | UP |
| 12-21 15:15–15:30 | $45,191.60 | $45,000.31 | -0.423% | DOWN |
| 12-21 15:00–15:15 | $44,997.86 | $45,191.60 | +0.431% | UP |
| 12-21 14:45–15:00 | $44,643.07 | $44,997.86 | +0.795% | UP |
| 12-21 14:30–14:45 | $44,973.20 | $44,643.07 | -0.734% | DOWN |

## ETH

- Windows on record: 646 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 332 up / 314 down (51% up)
- Typical move last 24h: ±0.212%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 16:15–16:30 | $1,477.93 | $1,478.19 | +0.018% | UP |
| 12-21 16:00–16:15 | $1,480.73 | $1,477.93 | -0.189% | DOWN |
| 12-21 15:45–16:00 | $1,476.80 | $1,480.73 | +0.266% | UP |
| 12-21 15:30–15:45 | $1,476.08 | $1,476.80 | +0.049% | UP |
| 12-21 15:15–15:30 | $1,481.49 | $1,476.08 | -0.365% | DOWN |
| 12-21 15:00–15:15 | $1,477.77 | $1,481.49 | +0.252% | UP |
| 12-21 14:45–15:00 | $1,469.51 | $1,477.77 | +0.562% | UP |
| 12-21 14:30–14:45 | $1,481.51 | $1,469.51 | -0.810% | DOWN |

Updated 2026-12-21 16:33 UTC. Data: `data/kalshi/windows15.csv`.
