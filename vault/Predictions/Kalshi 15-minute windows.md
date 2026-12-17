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

- Windows on record: 254 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 118 up / 136 down (46% up)
- Typical move last 24h: ±0.236%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 14:15–14:30 | $45,353.80 | $45,194.14 | -0.352% | DOWN |
| 12-17 14:00–14:15 | $45,515.60 | $45,353.80 | -0.355% | DOWN |
| 12-17 13:45–14:00 | $45,443.24 | $45,515.60 | +0.159% | UP |
| 12-17 13:30–13:45 | $45,538.73 | $45,443.24 | -0.210% | DOWN |
| 12-17 13:15–13:30 | $45,556.17 | $45,538.73 | -0.038% | DOWN |
| 12-17 13:00–13:15 | $45,541.16 | $45,556.17 | +0.033% | UP |
| 12-17 12:45–13:00 | $45,614.59 | $45,541.16 | -0.161% | DOWN |
| 12-17 12:30–12:45 | $45,757.97 | $45,614.59 | -0.313% | DOWN |

## ETH

- Windows on record: 254 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 56 up (YES) / 40 down (NO)
- Last 7 days: 132 up / 122 down (52% up)
- Typical move last 24h: ±0.255%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-17 14:15–14:30 | $1,447.13 | $1,439.22 | -0.547% | DOWN |
| 12-17 14:00–14:15 | $1,446.30 | $1,447.13 | +0.057% | UP |
| 12-17 13:45–14:00 | $1,438.33 | $1,446.30 | +0.554% | UP |
| 12-17 13:30–13:45 | $1,439.38 | $1,438.33 | -0.073% | DOWN |
| 12-17 13:15–13:30 | $1,440.40 | $1,439.38 | -0.071% | DOWN |
| 12-17 13:00–13:15 | $1,439.66 | $1,440.40 | +0.051% | UP |
| 12-17 12:45–13:00 | $1,438.30 | $1,439.66 | +0.095% | UP |
| 12-17 12:30–12:45 | $1,440.91 | $1,438.30 | -0.181% | DOWN |

Updated 2026-12-17 14:35 UTC. Data: `data/kalshi/windows15.csv`.
