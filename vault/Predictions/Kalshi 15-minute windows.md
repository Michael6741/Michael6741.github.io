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

- Windows on record: 1474 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.170%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 09:15–09:30 | $48,678.13 | $48,668.80 | -0.019% | DOWN |
| 12-30 09:00–09:15 | $48,771.14 | $48,678.13 | -0.191% | DOWN |
| 12-30 08:45–09:00 | $48,679.63 | $48,771.14 | +0.188% | UP |
| 12-30 08:30–08:45 | $48,651.60 | $48,679.63 | +0.058% | UP |
| 12-30 08:15–08:30 | $48,539.68 | $48,651.60 | +0.231% | UP |
| 12-30 08:00–08:15 | $48,558.64 | $48,539.68 | -0.039% | DOWN |
| 12-30 07:45–08:00 | $48,638.90 | $48,558.64 | -0.165% | DOWN |
| 12-30 07:30–07:45 | $48,479.21 | $48,638.90 | +0.329% | UP |

## ETH

- Windows on record: 1474 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.183%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 09:15–09:30 | $1,571.95 | $1,573.18 | +0.078% | UP |
| 12-30 09:00–09:15 | $1,577.91 | $1,571.95 | -0.378% | DOWN |
| 12-30 08:45–09:00 | $1,574.99 | $1,577.91 | +0.185% | UP |
| 12-30 08:30–08:45 | $1,573.88 | $1,574.99 | +0.070% | UP |
| 12-30 08:15–08:30 | $1,572.34 | $1,573.88 | +0.098% | UP |
| 12-30 08:00–08:15 | $1,572.90 | $1,572.34 | -0.036% | DOWN |
| 12-30 07:45–08:00 | $1,575.06 | $1,572.90 | -0.137% | DOWN |
| 12-30 07:30–07:45 | $1,566.25 | $1,575.06 | +0.562% | UP |

Updated 2026-12-30 09:34 UTC. Data: `data/kalshi/windows15.csv`.
