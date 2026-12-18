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

- Windows on record: 314 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 146 up / 168 down (46% up)
- Typical move last 24h: ±0.258%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 05:15–05:30 | $44,534.17 | $44,514.55 | -0.044% | DOWN |
| 12-18 05:00–05:15 | $44,577.14 | $44,534.17 | -0.096% | DOWN |
| 12-18 04:45–05:00 | $44,642.16 | $44,577.14 | -0.146% | DOWN |
| 12-18 04:30–04:45 | $44,711.96 | $44,642.16 | -0.156% | DOWN |
| 12-18 04:15–04:30 | $44,744.93 | $44,711.96 | -0.074% | DOWN |
| 12-18 04:00–04:15 | $44,679.93 | $44,744.93 | +0.145% | UP |
| 12-18 03:45–04:00 | $44,585.70 | $44,679.93 | +0.211% | UP |
| 12-18 03:30–03:45 | $44,429.02 | $44,585.70 | +0.353% | UP |

## ETH

- Windows on record: 314 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 160 up / 154 down (51% up)
- Typical move last 24h: ±0.284%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 05:15–05:30 | $1,423.77 | $1,422.76 | -0.071% | DOWN |
| 12-18 05:00–05:15 | $1,425.26 | $1,423.77 | -0.104% | DOWN |
| 12-18 04:45–05:00 | $1,426.57 | $1,425.26 | -0.092% | DOWN |
| 12-18 04:30–04:45 | $1,428.06 | $1,426.57 | -0.104% | DOWN |
| 12-18 04:15–04:30 | $1,428.89 | $1,428.06 | -0.058% | DOWN |
| 12-18 04:00–04:15 | $1,426.74 | $1,428.89 | +0.151% | UP |
| 12-18 03:45–04:00 | $1,424.08 | $1,426.74 | +0.187% | UP |
| 12-18 03:30–03:45 | $1,421.36 | $1,424.08 | +0.191% | UP |

Updated 2026-12-18 05:33 UTC. Data: `data/kalshi/windows15.csv`.
