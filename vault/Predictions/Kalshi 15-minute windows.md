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

- Windows on record: 586 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 280 up / 306 down (48% up)
- Typical move last 24h: ±0.182%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 01:15–01:30 | $45,863.34 | $45,914.83 | +0.112% | UP |
| 12-21 01:00–01:15 | $45,954.39 | $45,863.34 | -0.198% | DOWN |
| 12-21 00:45–01:00 | $46,111.83 | $45,954.39 | -0.341% | DOWN |
| 12-21 00:30–00:45 | $46,242.95 | $46,111.83 | -0.283% | DOWN |
| 12-21 00:15–00:30 | $46,226.94 | $46,242.95 | +0.035% | UP |
| 12-21 00:00–00:15 | $46,404.31 | $46,226.94 | -0.382% | DOWN |
| 12-20 23:45–00:00 | $46,309.52 | $46,404.31 | +0.205% | UP |
| 12-20 23:30–23:45 | $46,320.42 | $46,309.52 | -0.024% | DOWN |

## ETH

- Windows on record: 586 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 303 up / 283 down (52% up)
- Typical move last 24h: ±0.202%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-21 01:15–01:30 | $1,516.03 | $1,516.49 | +0.030% | UP |
| 12-21 01:00–01:15 | $1,522.52 | $1,516.03 | -0.426% | DOWN |
| 12-21 00:45–01:00 | $1,526.82 | $1,522.52 | -0.282% | DOWN |
| 12-21 00:30–00:45 | $1,532.94 | $1,526.82 | -0.399% | DOWN |
| 12-21 00:15–00:30 | $1,534.06 | $1,532.94 | -0.073% | DOWN |
| 12-21 00:00–00:15 | $1,540.10 | $1,534.06 | -0.392% | DOWN |
| 12-20 23:45–00:00 | $1,537.67 | $1,540.10 | +0.158% | UP |
| 12-20 23:30–23:45 | $1,536.62 | $1,537.67 | +0.068% | UP |

Updated 2026-12-21 01:33 UTC. Data: `data/kalshi/windows15.csv`.
