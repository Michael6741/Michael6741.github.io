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

- Windows on record: 418 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 197 up / 221 down (47% up)
- Typical move last 24h: ±0.255%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 07:15–07:30 | $47,070.38 | $47,105.12 | +0.074% | UP |
| 12-19 07:00–07:15 | $47,024.75 | $47,070.38 | +0.097% | UP |
| 12-19 06:45–07:00 | $47,035.20 | $47,024.75 | -0.022% | DOWN |
| 12-19 06:30–06:45 | $46,928.36 | $47,035.20 | +0.228% | UP |
| 12-19 06:15–06:30 | $46,951.24 | $46,928.36 | -0.049% | DOWN |
| 12-19 06:00–06:15 | $47,031.26 | $46,951.24 | -0.170% | DOWN |
| 12-19 05:45–06:00 | $46,922.69 | $47,031.26 | +0.231% | UP |
| 12-19 05:30–05:45 | $46,929.99 | $46,922.69 | -0.016% | DOWN |

## ETH

- Windows on record: 418 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 214 up / 204 down (51% up)
- Typical move last 24h: ±0.287%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 07:15–07:30 | $1,566.16 | $1,565.39 | -0.049% | DOWN |
| 12-19 07:00–07:15 | $1,564.88 | $1,566.16 | +0.082% | UP |
| 12-19 06:45–07:00 | $1,567.03 | $1,564.88 | -0.137% | DOWN |
| 12-19 06:30–06:45 | $1,563.11 | $1,567.03 | +0.251% | UP |
| 12-19 06:15–06:30 | $1,561.78 | $1,563.11 | +0.085% | UP |
| 12-19 06:00–06:15 | $1,566.86 | $1,561.78 | -0.324% | DOWN |
| 12-19 05:45–06:00 | $1,557.65 | $1,566.86 | +0.591% | UP |
| 12-19 05:30–05:45 | $1,554.14 | $1,557.65 | +0.226% | UP |

Updated 2026-12-19 07:34 UTC. Data: `data/kalshi/windows15.csv`.
