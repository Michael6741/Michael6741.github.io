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

- Windows on record: 146 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 64 up / 82 down (44% up)
- Typical move last 24h: ±0.278%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 09:15–09:30 | $44,143.12 | $43,694.57 | -1.016% | DOWN |
| 12-16 09:00–09:15 | $44,233.13 | $44,143.12 | -0.203% | DOWN |
| 12-16 08:45–09:00 | $44,383.43 | $44,233.13 | -0.339% | DOWN |
| 12-16 08:30–08:45 | $44,495.15 | $44,383.43 | -0.251% | DOWN |
| 12-16 08:15–08:30 | $44,354.80 | $44,495.15 | +0.316% | UP |
| 12-16 08:00–08:15 | $44,529.63 | $44,354.80 | -0.393% | DOWN |
| 12-16 07:45–08:00 | $44,503.45 | $44,529.63 | +0.059% | UP |
| 12-16 07:30–07:45 | $44,202.44 | $44,503.45 | +0.681% | UP |

## ETH

- Windows on record: 146 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 68 up / 78 down (47% up)
- Typical move last 24h: ±0.270%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-16 09:15–09:30 | $1,377.97 | $1,359.76 | -1.321% | DOWN |
| 12-16 09:00–09:15 | $1,377.85 | $1,377.97 | +0.009% | UP |
| 12-16 08:45–09:00 | $1,383.01 | $1,377.85 | -0.373% | DOWN |
| 12-16 08:30–08:45 | $1,385.40 | $1,383.01 | -0.172% | DOWN |
| 12-16 08:15–08:30 | $1,386.23 | $1,385.40 | -0.060% | DOWN |
| 12-16 08:00–08:15 | $1,394.10 | $1,386.23 | -0.565% | DOWN |
| 12-16 07:45–08:00 | $1,395.69 | $1,394.10 | -0.114% | DOWN |
| 12-16 07:30–07:45 | $1,392.26 | $1,395.69 | +0.246% | UP |

Updated 2026-12-16 09:33 UTC. Data: `data/kalshi/windows15.csv`.
