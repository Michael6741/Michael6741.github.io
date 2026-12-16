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

- Windows on record: 142 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 64 up / 78 down (45% up)
- Typical move last 24h: ±0.278%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 08:15–08:30 | $44,354.80 | $44,495.15 | +0.316% | UP |
| 12-16 08:00–08:15 | $44,529.63 | $44,354.80 | -0.393% | DOWN |
| 12-16 07:45–08:00 | $44,503.45 | $44,529.63 | +0.059% | UP |
| 12-16 07:30–07:45 | $44,202.44 | $44,503.45 | +0.681% | UP |
| 12-16 07:15–07:30 | $43,980.43 | $44,202.44 | +0.505% | UP |
| 12-16 07:00–07:15 | $44,349.05 | $43,980.43 | -0.831% | DOWN |
| 12-16 06:45–07:00 | $44,396.83 | $44,349.05 | -0.108% | DOWN |
| 12-16 06:30–06:45 | $44,442.17 | $44,396.83 | -0.102% | DOWN |

## ETH

- Windows on record: 142 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 67 up / 75 down (47% up)
- Typical move last 24h: ±0.266%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 08:15–08:30 | $1,386.23 | $1,385.40 | -0.060% | DOWN |
| 12-16 08:00–08:15 | $1,394.10 | $1,386.23 | -0.565% | DOWN |
| 12-16 07:45–08:00 | $1,395.69 | $1,394.10 | -0.114% | DOWN |
| 12-16 07:30–07:45 | $1,392.26 | $1,395.69 | +0.246% | UP |
| 12-16 07:15–07:30 | $1,385.51 | $1,392.26 | +0.487% | UP |
| 12-16 07:00–07:15 | $1,391.36 | $1,385.51 | -0.420% | DOWN |
| 12-16 06:45–07:00 | $1,391.81 | $1,391.36 | -0.032% | DOWN |
| 12-16 06:30–06:45 | $1,396.04 | $1,391.81 | -0.303% | DOWN |

Updated 2026-12-16 08:33 UTC. Data: `data/kalshi/windows15.csv`.
