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

- Windows on record: 346 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 41 up (YES) / 55 down (NO)
- Last 7 days: 158 up / 188 down (46% up)
- Typical move last 24h: ±0.258%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 13:15–13:30 | $44,031.29 | $43,948.88 | -0.187% | DOWN |
| 12-18 13:00–13:15 | $44,267.75 | $44,031.29 | -0.534% | DOWN |
| 12-18 12:45–13:00 | $44,429.93 | $44,267.75 | -0.365% | DOWN |
| 12-18 12:30–12:45 | $44,509.25 | $44,429.93 | -0.178% | DOWN |
| 12-18 12:15–12:30 | $44,522.05 | $44,509.25 | -0.029% | DOWN |
| 12-18 12:00–12:15 | $44,468.69 | $44,522.05 | +0.120% | UP |
| 12-18 11:45–12:00 | $44,424.42 | $44,468.69 | +0.100% | UP |
| 12-18 11:30–11:45 | $44,452.01 | $44,424.42 | -0.062% | DOWN |

## ETH

- Windows on record: 346 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 174 up / 172 down (50% up)
- Typical move last 24h: ±0.272%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 13:15–13:30 | $1,428.28 | $1,427.99 | -0.020% | DOWN |
| 12-18 13:00–13:15 | $1,430.46 | $1,428.28 | -0.152% | DOWN |
| 12-18 12:45–13:00 | $1,436.56 | $1,430.46 | -0.425% | DOWN |
| 12-18 12:30–12:45 | $1,438.58 | $1,436.56 | -0.140% | DOWN |
| 12-18 12:15–12:30 | $1,440.17 | $1,438.58 | -0.110% | DOWN |
| 12-18 12:00–12:15 | $1,438.63 | $1,440.17 | +0.107% | UP |
| 12-18 11:45–12:00 | $1,440.30 | $1,438.63 | -0.116% | DOWN |
| 12-18 11:30–11:45 | $1,439.87 | $1,440.30 | +0.030% | UP |

Updated 2026-12-18 13:34 UTC. Data: `data/kalshi/windows15.csv`.
