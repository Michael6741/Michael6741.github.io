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

- Windows on record: 1394 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.166%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 13:15–13:30 | $48,257.13 | $48,186.80 | -0.146% | DOWN |
| 12-29 13:00–13:15 | $48,317.32 | $48,257.13 | -0.125% | DOWN |
| 12-29 12:45–13:00 | $48,254.88 | $48,317.32 | +0.129% | UP |
| 12-29 12:30–12:45 | $48,341.58 | $48,254.88 | -0.179% | DOWN |
| 12-29 12:15–12:30 | $48,282.79 | $48,341.58 | +0.122% | UP |
| 12-29 12:00–12:15 | $48,234.49 | $48,282.79 | +0.100% | UP |
| 12-29 11:45–12:00 | $48,336.67 | $48,234.49 | -0.211% | DOWN |
| 12-29 11:30–11:45 | $48,278.18 | $48,336.67 | +0.121% | UP |

## ETH

- Windows on record: 1394 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.173%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-29 13:15–13:30 | $1,547.53 | $1,546.95 | -0.037% | DOWN |
| 12-29 13:00–13:15 | $1,548.22 | $1,547.53 | -0.045% | DOWN |
| 12-29 12:45–13:00 | $1,545.30 | $1,548.22 | +0.189% | UP |
| 12-29 12:30–12:45 | $1,548.83 | $1,545.30 | -0.228% | DOWN |
| 12-29 12:15–12:30 | $1,547.72 | $1,548.83 | +0.072% | UP |
| 12-29 12:00–12:15 | $1,547.11 | $1,547.72 | +0.039% | UP |
| 12-29 11:45–12:00 | $1,549.76 | $1,547.11 | -0.171% | DOWN |
| 12-29 11:30–11:45 | $1,549.06 | $1,549.76 | +0.045% | UP |

Updated 2026-12-29 13:34 UTC. Data: `data/kalshi/windows15.csv`.
