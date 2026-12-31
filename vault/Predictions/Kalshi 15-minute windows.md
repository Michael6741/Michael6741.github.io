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

- Windows on record: 1546 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 346 up / 326 down (51% up)
- Typical move last 24h: ±0.250%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 03:15–03:30 | $50,740.03 | $50,816.65 | +0.151% | UP |
| 12-31 03:00–03:15 | $50,942.13 | $50,740.03 | -0.397% | DOWN |
| 12-31 02:45–03:00 | $50,857.82 | $50,942.13 | +0.166% | UP |
| 12-31 02:30–02:45 | $50,941.83 | $50,857.82 | -0.165% | DOWN |
| 12-31 02:15–02:30 | $50,790.72 | $50,941.83 | +0.297% | UP |
| 12-31 02:00–02:15 | $50,841.45 | $50,790.72 | -0.100% | DOWN |
| 12-31 01:45–02:00 | $50,719.30 | $50,841.45 | +0.241% | UP |
| 12-31 01:30–01:45 | $51,406.14 | $50,719.30 | -1.336% | DOWN |

## ETH

- Windows on record: 1546 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.268%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 03:15–03:30 | $1,638.97 | $1,638.87 | -0.006% | DOWN |
| 12-31 03:00–03:15 | $1,646.72 | $1,638.97 | -0.471% | DOWN |
| 12-31 02:45–03:00 | $1,643.59 | $1,646.72 | +0.190% | UP |
| 12-31 02:30–02:45 | $1,644.33 | $1,643.59 | -0.045% | DOWN |
| 12-31 02:15–02:30 | $1,641.87 | $1,644.33 | +0.150% | UP |
| 12-31 02:00–02:15 | $1,641.14 | $1,641.87 | +0.044% | UP |
| 12-31 01:45–02:00 | $1,633.27 | $1,641.14 | +0.482% | UP |
| 12-31 01:30–01:45 | $1,651.65 | $1,633.27 | -1.113% | DOWN |

Updated 2026-12-31 03:33 UTC. Data: `data/kalshi/windows15.csv`.
