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

- Windows on record: 422 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 199 up / 223 down (47% up)
- Typical move last 24h: ±0.255%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 08:15–08:30 | $47,286.97 | $47,221.53 | -0.138% | DOWN |
| 12-19 08:00–08:15 | $47,218.20 | $47,286.97 | +0.146% | UP |
| 12-19 07:45–08:00 | $47,074.23 | $47,218.20 | +0.306% | UP |
| 12-19 07:30–07:45 | $47,105.12 | $47,074.23 | -0.066% | DOWN |
| 12-19 07:15–07:30 | $47,070.38 | $47,105.12 | +0.074% | UP |
| 12-19 07:00–07:15 | $47,024.75 | $47,070.38 | +0.097% | UP |
| 12-19 06:45–07:00 | $47,035.20 | $47,024.75 | -0.022% | DOWN |
| 12-19 06:30–06:45 | $46,928.36 | $47,035.20 | +0.228% | UP |

## ETH

- Windows on record: 422 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 217 up / 205 down (51% up)
- Typical move last 24h: ±0.299%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 08:15–08:30 | $1,582.74 | $1,576.89 | -0.370% | DOWN |
| 12-19 08:00–08:15 | $1,574.99 | $1,582.74 | +0.492% | UP |
| 12-19 07:45–08:00 | $1,569.22 | $1,574.99 | +0.368% | UP |
| 12-19 07:30–07:45 | $1,565.39 | $1,569.22 | +0.245% | UP |
| 12-19 07:15–07:30 | $1,566.16 | $1,565.39 | -0.049% | DOWN |
| 12-19 07:00–07:15 | $1,564.88 | $1,566.16 | +0.082% | UP |
| 12-19 06:45–07:00 | $1,567.03 | $1,564.88 | -0.137% | DOWN |
| 12-19 06:30–06:45 | $1,563.11 | $1,567.03 | +0.251% | UP |

Updated 2026-12-19 08:34 UTC. Data: `data/kalshi/windows15.csv`.
