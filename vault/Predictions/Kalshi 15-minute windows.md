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

- Windows on record: 178 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 77 up / 101 down (43% up)
- Typical move last 24h: ±0.289%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 17:15–17:30 | $42,913.35 | $42,891.56 | -0.051% | DOWN |
| 12-16 17:00–17:15 | $42,802.52 | $42,913.35 | +0.259% | UP |
| 12-16 16:45–17:00 | $42,717.28 | $42,802.52 | +0.200% | UP |
| 12-16 16:30–16:45 | $42,621.76 | $42,717.28 | +0.224% | UP |
| 12-16 16:15–16:30 | $42,732.69 | $42,621.76 | -0.260% | DOWN |
| 12-16 16:00–16:15 | $42,775.96 | $42,732.69 | -0.101% | DOWN |
| 12-16 15:45–16:00 | $42,790.32 | $42,775.96 | -0.034% | DOWN |
| 12-16 15:30–15:45 | $43,050.23 | $42,790.32 | -0.604% | DOWN |

## ETH

- Windows on record: 178 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 85 up / 93 down (48% up)
- Typical move last 24h: ±0.299%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 17:15–17:30 | $1,314.98 | $1,315.16 | +0.014% | UP |
| 12-16 17:00–17:15 | $1,310.65 | $1,314.98 | +0.330% | UP |
| 12-16 16:45–17:00 | $1,311.37 | $1,310.65 | -0.055% | DOWN |
| 12-16 16:30–16:45 | $1,309.27 | $1,311.37 | +0.160% | UP |
| 12-16 16:15–16:30 | $1,314.97 | $1,309.27 | -0.433% | DOWN |
| 12-16 16:00–16:15 | $1,312.72 | $1,314.97 | +0.171% | UP |
| 12-16 15:45–16:00 | $1,315.73 | $1,312.72 | -0.229% | DOWN |
| 12-16 15:30–15:45 | $1,320.69 | $1,315.73 | -0.376% | DOWN |

Updated 2026-12-16 17:33 UTC. Data: `data/kalshi/windows15.csv`.
