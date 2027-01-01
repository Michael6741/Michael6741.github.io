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

- Windows on record: 1638 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 338 up / 334 down (50% up)
- Typical move last 24h: ±0.185%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 04:15–04:30 | $49,164.54 | $49,170.23 | +0.012% | UP |
| 01-01 04:00–04:15 | $49,159.04 | $49,164.54 | +0.011% | UP |
| 01-01 03:45–04:00 | $49,221.73 | $49,159.04 | -0.127% | DOWN |
| 01-01 03:30–03:45 | $49,263.40 | $49,221.73 | -0.085% | DOWN |
| 01-01 03:15–03:30 | $49,272.82 | $49,263.40 | -0.019% | DOWN |
| 01-01 03:00–03:15 | $49,289.18 | $49,272.82 | -0.033% | DOWN |
| 01-01 02:45–03:00 | $49,241.65 | $49,289.18 | +0.097% | UP |
| 01-01 02:30–02:45 | $49,186.41 | $49,241.65 | +0.112% | UP |

## ETH

- Windows on record: 1638 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 43 up (YES) / 53 down (NO)
- Last 7 days: 343 up / 329 down (51% up)
- Typical move last 24h: ±0.188%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-01 04:15–04:30 | $1,590.00 | $1,590.36 | +0.023% | UP |
| 01-01 04:00–04:15 | $1,590.96 | $1,590.00 | -0.060% | DOWN |
| 01-01 03:45–04:00 | $1,591.22 | $1,590.96 | -0.016% | DOWN |
| 01-01 03:30–03:45 | $1,592.89 | $1,591.22 | -0.105% | DOWN |
| 01-01 03:15–03:30 | $1,592.34 | $1,592.89 | +0.035% | UP |
| 01-01 03:00–03:15 | $1,592.85 | $1,592.34 | -0.032% | DOWN |
| 01-01 02:45–03:00 | $1,592.18 | $1,592.85 | +0.042% | UP |
| 01-01 02:30–02:45 | $1,588.35 | $1,592.18 | +0.241% | UP |

Updated 2027-01-01 04:33 UTC. Data: `data/kalshi/windows15.csv`.
