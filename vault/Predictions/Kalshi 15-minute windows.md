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

- Windows on record: 1390 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.169%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 12:15–12:30 | $48,282.79 | $48,341.58 | +0.122% | UP |
| 12-29 12:00–12:15 | $48,234.49 | $48,282.79 | +0.100% | UP |
| 12-29 11:45–12:00 | $48,336.67 | $48,234.49 | -0.211% | DOWN |
| 12-29 11:30–11:45 | $48,278.18 | $48,336.67 | +0.121% | UP |
| 12-29 11:15–11:30 | $48,190.50 | $48,278.18 | +0.182% | UP |
| 12-29 11:00–11:15 | $48,277.71 | $48,190.50 | -0.181% | DOWN |
| 12-29 10:45–11:00 | $48,315.93 | $48,277.71 | -0.079% | DOWN |
| 12-29 10:30–10:45 | $48,525.13 | $48,315.93 | -0.431% | DOWN |

## ETH

- Windows on record: 1390 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.174%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 12:15–12:30 | $1,547.72 | $1,548.83 | +0.072% | UP |
| 12-29 12:00–12:15 | $1,547.11 | $1,547.72 | +0.039% | UP |
| 12-29 11:45–12:00 | $1,549.76 | $1,547.11 | -0.171% | DOWN |
| 12-29 11:30–11:45 | $1,549.06 | $1,549.76 | +0.045% | UP |
| 12-29 11:15–11:30 | $1,545.55 | $1,549.06 | +0.227% | UP |
| 12-29 11:00–11:15 | $1,547.74 | $1,545.55 | -0.141% | DOWN |
| 12-29 10:45–11:00 | $1,550.61 | $1,547.74 | -0.185% | DOWN |
| 12-29 10:30–10:45 | $1,556.03 | $1,550.61 | -0.348% | DOWN |

Updated 2026-12-29 12:34 UTC. Data: `data/kalshi/windows15.csv`.
