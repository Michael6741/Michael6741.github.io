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

- Windows on record: 642 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 304 up / 338 down (47% up)
- Typical move last 24h: ±0.198%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 15:15–15:30 | $45,191.60 | $45,000.31 | -0.423% | DOWN |
| 12-21 15:00–15:15 | $44,997.86 | $45,191.60 | +0.431% | UP |
| 12-21 14:45–15:00 | $44,643.07 | $44,997.86 | +0.795% | UP |
| 12-21 14:30–14:45 | $44,973.20 | $44,643.07 | -0.734% | DOWN |
| 12-21 14:15–14:30 | $45,035.70 | $44,973.20 | -0.139% | DOWN |
| 12-21 14:00–14:15 | $45,108.44 | $45,035.70 | -0.161% | DOWN |
| 12-21 13:45–14:00 | $45,023.18 | $45,108.44 | +0.189% | UP |
| 12-21 13:30–13:45 | $44,967.19 | $45,023.18 | +0.124% | UP |

## ETH

- Windows on record: 642 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 329 up / 313 down (51% up)
- Typical move last 24h: ±0.213%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 15:15–15:30 | $1,481.49 | $1,476.08 | -0.365% | DOWN |
| 12-21 15:00–15:15 | $1,477.77 | $1,481.49 | +0.252% | UP |
| 12-21 14:45–15:00 | $1,469.51 | $1,477.77 | +0.562% | UP |
| 12-21 14:30–14:45 | $1,481.51 | $1,469.51 | -0.810% | DOWN |
| 12-21 14:15–14:30 | $1,485.72 | $1,481.51 | -0.283% | DOWN |
| 12-21 14:00–14:15 | $1,487.40 | $1,485.72 | -0.113% | DOWN |
| 12-21 13:45–14:00 | $1,482.19 | $1,487.40 | +0.351% | UP |
| 12-21 13:30–13:45 | $1,482.52 | $1,482.19 | -0.022% | DOWN |

Updated 2026-12-21 15:34 UTC. Data: `data/kalshi/windows15.csv`.
