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

- Windows on record: 910 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 334 up / 338 down (50% up)
- Typical move last 24h: ±0.150%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 12:15–12:30 | $48,255.97 | $48,332.10 | +0.158% | UP |
| 12-24 12:00–12:15 | $48,267.62 | $48,255.97 | -0.024% | DOWN |
| 12-24 11:45–12:00 | $48,270.48 | $48,267.62 | -0.006% | DOWN |
| 12-24 11:30–11:45 | $48,191.35 | $48,270.48 | +0.164% | UP |
| 12-24 11:15–11:30 | $48,192.98 | $48,191.35 | -0.003% | DOWN |
| 12-24 11:00–11:15 | $48,196.79 | $48,192.98 | -0.008% | DOWN |
| 12-24 10:45–11:00 | $48,279.30 | $48,196.79 | -0.171% | DOWN |
| 12-24 10:30–10:45 | $48,252.75 | $48,279.30 | +0.055% | UP |

## ETH

- Windows on record: 910 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 354 up / 318 down (53% up)
- Typical move last 24h: ±0.182%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-24 12:15–12:30 | $1,562.50 | $1,563.77 | +0.081% | UP |
| 12-24 12:00–12:15 | $1,562.19 | $1,562.50 | +0.020% | UP |
| 12-24 11:45–12:00 | $1,561.31 | $1,562.19 | +0.056% | UP |
| 12-24 11:30–11:45 | $1,561.34 | $1,561.31 | -0.002% | DOWN |
| 12-24 11:15–11:30 | $1,563.02 | $1,561.34 | -0.107% | DOWN |
| 12-24 11:00–11:15 | $1,566.62 | $1,563.02 | -0.230% | DOWN |
| 12-24 10:45–11:00 | $1,569.25 | $1,566.62 | -0.168% | DOWN |
| 12-24 10:30–10:45 | $1,568.12 | $1,569.25 | +0.072% | UP |

Updated 2026-12-24 12:34 UTC. Data: `data/kalshi/windows15.csv`.
