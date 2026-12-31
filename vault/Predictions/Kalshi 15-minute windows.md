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

- Windows on record: 1534 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 342 up / 330 down (51% up)
- Typical move last 24h: ±0.236%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 00:15–00:30 | $49,928.60 | $50,685.37 | +1.516% | UP |
| 12-31 00:00–00:15 | $49,939.42 | $49,928.60 | -0.022% | DOWN |
| 12-30 23:45–00:00 | $49,728.94 | $49,939.42 | +0.423% | UP |
| 12-30 23:30–23:45 | $49,748.81 | $49,728.94 | -0.040% | DOWN |
| 12-30 23:15–23:30 | $49,766.77 | $49,748.81 | -0.036% | DOWN |
| 12-30 23:00–23:15 | $49,565.69 | $49,766.77 | +0.406% | UP |
| 12-30 22:45–23:00 | $49,751.57 | $49,565.69 | -0.374% | DOWN |
| 12-30 22:30–22:45 | $49,535.50 | $49,751.57 | +0.436% | UP |

## ETH

- Windows on record: 1534 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.249%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 00:15–00:30 | $1,595.72 | $1,614.11 | +1.153% | UP |
| 12-31 00:00–00:15 | $1,594.73 | $1,595.72 | +0.062% | UP |
| 12-30 23:45–00:00 | $1,585.93 | $1,594.73 | +0.555% | UP |
| 12-30 23:30–23:45 | $1,581.23 | $1,585.93 | +0.297% | UP |
| 12-30 23:15–23:30 | $1,581.55 | $1,581.23 | -0.020% | DOWN |
| 12-30 23:00–23:15 | $1,578.31 | $1,581.55 | +0.205% | UP |
| 12-30 22:45–23:00 | $1,584.32 | $1,578.31 | -0.379% | DOWN |
| 12-30 22:30–22:45 | $1,584.05 | $1,584.32 | +0.017% | UP |

Updated 2026-12-31 00:34 UTC. Data: `data/kalshi/windows15.csv`.
