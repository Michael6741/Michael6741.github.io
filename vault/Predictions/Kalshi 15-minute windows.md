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

- Windows on record: 138 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 47 up (YES) / 49 down (NO)
- Last 7 days: 61 up / 77 down (44% up)
- Typical move last 24h: ±0.277%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 07:15–07:30 | $43,980.43 | $44,202.44 | +0.505% | UP |
| 12-16 07:00–07:15 | $44,349.05 | $43,980.43 | -0.831% | DOWN |
| 12-16 06:45–07:00 | $44,396.83 | $44,349.05 | -0.108% | DOWN |
| 12-16 06:30–06:45 | $44,442.17 | $44,396.83 | -0.102% | DOWN |
| 12-16 06:15–06:30 | $44,671.56 | $44,442.17 | -0.513% | DOWN |
| 12-16 06:00–06:15 | $44,707.07 | $44,671.56 | -0.079% | DOWN |
| 12-16 05:45–06:00 | $44,890.32 | $44,707.07 | -0.408% | DOWN |
| 12-16 05:30–05:45 | $44,916.36 | $44,890.32 | -0.058% | DOWN |

## ETH

- Windows on record: 138 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 66 up / 72 down (48% up)
- Typical move last 24h: ±0.268%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 07:15–07:30 | $1,385.51 | $1,392.26 | +0.487% | UP |
| 12-16 07:00–07:15 | $1,391.36 | $1,385.51 | -0.420% | DOWN |
| 12-16 06:45–07:00 | $1,391.81 | $1,391.36 | -0.032% | DOWN |
| 12-16 06:30–06:45 | $1,396.04 | $1,391.81 | -0.303% | DOWN |
| 12-16 06:15–06:30 | $1,402.61 | $1,396.04 | -0.468% | DOWN |
| 12-16 06:00–06:15 | $1,404.11 | $1,402.61 | -0.107% | DOWN |
| 12-16 05:45–06:00 | $1,408.36 | $1,404.11 | -0.302% | DOWN |
| 12-16 05:30–05:45 | $1,407.52 | $1,408.36 | +0.060% | UP |

Updated 2026-12-16 07:33 UTC. Data: `data/kalshi/windows15.csv`.
