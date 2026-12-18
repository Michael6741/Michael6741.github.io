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

- Windows on record: 350 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 42 up (YES) / 54 down (NO)
- Last 7 days: 160 up / 190 down (46% up)
- Typical move last 24h: ±0.256%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 14:15–14:30 | $44,000.66 | $44,190.92 | +0.432% | UP |
| 12-18 14:00–14:15 | $44,053.23 | $44,000.66 | -0.119% | DOWN |
| 12-18 13:45–14:00 | $43,925.89 | $44,053.23 | +0.290% | UP |
| 12-18 13:30–13:45 | $43,948.88 | $43,925.89 | -0.052% | DOWN |
| 12-18 13:15–13:30 | $44,031.29 | $43,948.88 | -0.187% | DOWN |
| 12-18 13:00–13:15 | $44,267.75 | $44,031.29 | -0.534% | DOWN |
| 12-18 12:45–13:00 | $44,429.93 | $44,267.75 | -0.365% | DOWN |
| 12-18 12:30–12:45 | $44,509.25 | $44,429.93 | -0.178% | DOWN |

## ETH

- Windows on record: 350 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 177 up / 173 down (51% up)
- Typical move last 24h: ±0.271%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 14:15–14:30 | $1,426.17 | $1,438.03 | +0.832% | UP |
| 12-18 14:00–14:15 | $1,425.65 | $1,426.17 | +0.036% | UP |
| 12-18 13:45–14:00 | $1,424.73 | $1,425.65 | +0.065% | UP |
| 12-18 13:30–13:45 | $1,427.99 | $1,424.73 | -0.228% | DOWN |
| 12-18 13:15–13:30 | $1,428.28 | $1,427.99 | -0.020% | DOWN |
| 12-18 13:00–13:15 | $1,430.46 | $1,428.28 | -0.152% | DOWN |
| 12-18 12:45–13:00 | $1,436.56 | $1,430.46 | -0.425% | DOWN |
| 12-18 12:30–12:45 | $1,438.58 | $1,436.56 | -0.140% | DOWN |

Updated 2026-12-18 14:35 UTC. Data: `data/kalshi/windows15.csv`.
