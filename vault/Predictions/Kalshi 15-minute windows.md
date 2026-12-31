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

- Windows on record: 1568 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.252%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 10:45–11:00 | $50,922.64 | $50,831.62 | -0.179% | DOWN |
| 12-31 10:30–10:45 | $50,736.76 | $50,922.64 | +0.366% | UP |
| 12-31 10:15–10:30 | $50,906.18 | $50,736.76 | -0.333% | DOWN |
| 12-31 10:00–10:15 | $50,810.98 | $50,906.18 | +0.187% | UP |
| 12-31 07:45–08:00 | $51,218.79 | $51,199.46 | -0.038% | DOWN |
| 12-31 07:30–07:45 | $51,031.24 | $51,218.79 | +0.367% | UP |
| 12-31 07:15–07:30 | $50,812.16 | $51,031.24 | +0.431% | UP |
| 12-31 07:00–07:15 | $50,923.98 | $50,812.16 | -0.220% | DOWN |

## ETH

- Windows on record: 1568 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.253%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 10:45–11:00 | $1,632.67 | $1,631.40 | -0.078% | DOWN |
| 12-31 10:30–10:45 | $1,630.59 | $1,632.67 | +0.128% | UP |
| 12-31 10:15–10:30 | $1,634.30 | $1,630.59 | -0.227% | DOWN |
| 12-31 10:00–10:15 | $1,632.16 | $1,634.30 | +0.131% | UP |
| 12-31 07:45–08:00 | $1,646.51 | $1,643.50 | -0.183% | DOWN |
| 12-31 07:30–07:45 | $1,643.24 | $1,646.51 | +0.199% | UP |
| 12-31 07:15–07:30 | $1,637.14 | $1,643.24 | +0.373% | UP |
| 12-31 07:00–07:15 | $1,641.16 | $1,637.14 | -0.245% | DOWN |

Updated 2026-12-31 11:06 UTC. Data: `data/kalshi/windows15.csv`.
