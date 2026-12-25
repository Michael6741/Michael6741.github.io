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

- Windows on record: 974 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 337 up / 335 down (50% up)
- Typical move last 24h: ±0.231%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 04:15–04:30 | $49,279.12 | $49,236.39 | -0.087% | DOWN |
| 12-25 04:00–04:15 | $49,348.84 | $49,279.12 | -0.141% | DOWN |
| 12-25 03:45–04:00 | $49,409.77 | $49,348.84 | -0.123% | DOWN |
| 12-25 03:30–03:45 | $49,220.94 | $49,409.77 | +0.384% | UP |
| 12-25 03:15–03:30 | $49,226.53 | $49,220.94 | -0.011% | DOWN |
| 12-25 03:00–03:15 | $49,339.37 | $49,226.53 | -0.229% | DOWN |
| 12-25 02:45–03:00 | $49,464.63 | $49,339.37 | -0.253% | DOWN |
| 12-25 02:30–02:45 | $49,470.60 | $49,464.63 | -0.012% | DOWN |

## ETH

- Windows on record: 974 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.215%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-25 04:15–04:30 | $1,564.86 | $1,563.10 | -0.113% | DOWN |
| 12-25 04:00–04:15 | $1,564.49 | $1,564.86 | +0.024% | UP |
| 12-25 03:45–04:00 | $1,565.22 | $1,564.49 | -0.047% | DOWN |
| 12-25 03:30–03:45 | $1,561.22 | $1,565.22 | +0.256% | UP |
| 12-25 03:15–03:30 | $1,559.13 | $1,561.22 | +0.134% | UP |
| 12-25 03:00–03:15 | $1,562.41 | $1,559.13 | -0.210% | DOWN |
| 12-25 02:45–03:00 | $1,566.35 | $1,562.41 | -0.252% | DOWN |
| 12-25 02:30–02:45 | $1,567.22 | $1,566.35 | -0.056% | DOWN |

Updated 2026-12-25 04:33 UTC. Data: `data/kalshi/windows15.csv`.
