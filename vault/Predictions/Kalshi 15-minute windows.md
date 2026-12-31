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

- Windows on record: 1542 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 345 up / 327 down (51% up)
- Typical move last 24h: ±0.253%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 02:15–02:30 | $50,790.72 | $50,941.83 | +0.297% | UP |
| 12-31 02:00–02:15 | $50,841.45 | $50,790.72 | -0.100% | DOWN |
| 12-31 01:45–02:00 | $50,719.30 | $50,841.45 | +0.241% | UP |
| 12-31 01:30–01:45 | $51,406.14 | $50,719.30 | -1.336% | DOWN |
| 12-31 01:15–01:30 | $51,377.29 | $51,406.14 | +0.056% | UP |
| 12-31 01:00–01:15 | $50,988.69 | $51,377.29 | +0.762% | UP |
| 12-31 00:45–01:00 | $50,870.80 | $50,988.69 | +0.232% | UP |
| 12-31 00:30–00:45 | $50,685.37 | $50,870.80 | +0.366% | UP |

## ETH

- Windows on record: 1542 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 53 up (YES) / 43 down (NO)
- Last 7 days: 351 up / 321 down (52% up)
- Typical move last 24h: ±0.271%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 02:15–02:30 | $1,641.87 | $1,644.33 | +0.150% | UP |
| 12-31 02:00–02:15 | $1,641.14 | $1,641.87 | +0.044% | UP |
| 12-31 01:45–02:00 | $1,633.27 | $1,641.14 | +0.482% | UP |
| 12-31 01:30–01:45 | $1,651.65 | $1,633.27 | -1.113% | DOWN |
| 12-31 01:15–01:30 | $1,645.76 | $1,651.65 | +0.358% | UP |
| 12-31 01:00–01:15 | $1,634.49 | $1,645.76 | +0.690% | UP |
| 12-31 00:45–01:00 | $1,622.85 | $1,634.49 | +0.717% | UP |
| 12-31 00:30–00:45 | $1,614.11 | $1,622.85 | +0.541% | UP |

Updated 2026-12-31 02:35 UTC. Data: `data/kalshi/windows15.csv`.
