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

- Windows on record: 1578 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 342 up / 330 down (51% up)
- Typical move last 24h: ±0.255%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 13:15–13:30 | $50,889.67 | $50,835.53 | -0.106% | DOWN |
| 12-31 13:00–13:15 | $50,928.04 | $50,889.67 | -0.075% | DOWN |
| 12-31 12:45–13:00 | $50,970.99 | $50,928.04 | -0.084% | DOWN |
| 12-31 12:30–12:45 | $50,822.58 | $50,970.99 | +0.292% | UP |
| 12-31 12:15–12:30 | $50,946.11 | $50,822.58 | -0.242% | DOWN |
| 12-31 12:00–12:15 | $50,995.42 | $50,946.11 | -0.097% | DOWN |
| 12-31 11:45–12:00 | $51,026.63 | $50,995.42 | -0.061% | DOWN |
| 12-31 11:30–11:45 | $50,966.10 | $51,026.63 | +0.119% | UP |

## ETH

- Windows on record: 1578 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 349 up / 323 down (52% up)
- Typical move last 24h: ±0.253%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-31 13:15–13:30 | $1,635.06 | $1,633.77 | -0.079% | DOWN |
| 12-31 13:00–13:15 | $1,636.99 | $1,635.06 | -0.118% | DOWN |
| 12-31 12:45–13:00 | $1,638.50 | $1,636.99 | -0.092% | DOWN |
| 12-31 12:30–12:45 | $1,633.48 | $1,638.50 | +0.307% | UP |
| 12-31 12:15–12:30 | $1,636.78 | $1,633.48 | -0.202% | DOWN |
| 12-31 12:00–12:15 | $1,639.80 | $1,636.78 | -0.184% | DOWN |
| 12-31 11:45–12:00 | $1,639.86 | $1,639.80 | -0.004% | DOWN |
| 12-31 11:30–11:45 | $1,637.62 | $1,639.86 | +0.137% | UP |

Updated 2026-12-31 13:33 UTC. Data: `data/kalshi/windows15.csv`.
