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

- Windows on record: 174 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 74 up / 100 down (43% up)
- Typical move last 24h: ±0.287%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 16:15–16:30 | $42,732.69 | $42,621.76 | -0.260% | DOWN |
| 12-16 16:00–16:15 | $42,775.96 | $42,732.69 | -0.101% | DOWN |
| 12-16 15:45–16:00 | $42,790.32 | $42,775.96 | -0.034% | DOWN |
| 12-16 15:30–15:45 | $43,050.23 | $42,790.32 | -0.604% | DOWN |
| 12-16 15:15–15:30 | $43,252.76 | $43,050.23 | -0.468% | DOWN |
| 12-16 15:00–15:15 | $43,402.50 | $43,252.76 | -0.345% | DOWN |
| 12-16 14:45–15:00 | $43,427.50 | $43,402.50 | -0.058% | DOWN |
| 12-16 14:30–14:45 | $43,359.28 | $43,427.50 | +0.157% | UP |

## ETH

- Windows on record: 174 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 82 up / 92 down (47% up)
- Typical move last 24h: ±0.301%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 16:15–16:30 | $1,314.97 | $1,309.27 | -0.433% | DOWN |
| 12-16 16:00–16:15 | $1,312.72 | $1,314.97 | +0.171% | UP |
| 12-16 15:45–16:00 | $1,315.73 | $1,312.72 | -0.229% | DOWN |
| 12-16 15:30–15:45 | $1,320.69 | $1,315.73 | -0.376% | DOWN |
| 12-16 15:15–15:30 | $1,331.49 | $1,320.69 | -0.811% | DOWN |
| 12-16 15:00–15:15 | $1,337.42 | $1,331.49 | -0.443% | DOWN |
| 12-16 14:45–15:00 | $1,340.96 | $1,337.42 | -0.264% | DOWN |
| 12-16 14:30–14:45 | $1,338.50 | $1,340.96 | +0.184% | UP |

Updated 2026-12-16 16:34 UTC. Data: `data/kalshi/windows15.csv`.
