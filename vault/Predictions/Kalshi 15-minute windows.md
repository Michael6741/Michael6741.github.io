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

- Windows on record: 1758 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.202%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 10:15–10:30 | $46,971.74 | $47,174.58 | +0.432% | UP |
| 01-02 10:00–10:15 | $46,881.14 | $46,971.74 | +0.193% | UP |
| 01-02 09:45–10:00 | $46,975.32 | $46,881.14 | -0.201% | DOWN |
| 01-02 09:30–09:45 | $46,973.90 | $46,975.32 | +0.003% | UP |
| 01-02 09:15–09:30 | $46,956.74 | $46,973.90 | +0.036% | UP |
| 01-02 09:00–09:15 | $46,889.29 | $46,956.74 | +0.144% | UP |
| 01-02 08:45–09:00 | $46,796.79 | $46,889.29 | +0.198% | UP |
| 01-02 08:30–08:45 | $46,849.83 | $46,796.79 | -0.113% | DOWN |

## ETH

- Windows on record: 1758 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.216%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 10:15–10:30 | $1,522.64 | $1,526.79 | +0.273% | UP |
| 01-02 10:00–10:15 | $1,519.83 | $1,522.64 | +0.185% | UP |
| 01-02 09:45–10:00 | $1,523.94 | $1,519.83 | -0.270% | DOWN |
| 01-02 09:30–09:45 | $1,525.25 | $1,523.94 | -0.086% | DOWN |
| 01-02 09:15–09:30 | $1,525.03 | $1,525.25 | +0.014% | UP |
| 01-02 09:00–09:15 | $1,522.08 | $1,525.03 | +0.194% | UP |
| 01-02 08:45–09:00 | $1,520.90 | $1,522.08 | +0.078% | UP |
| 01-02 08:30–08:45 | $1,522.07 | $1,520.90 | -0.077% | DOWN |

Updated 2027-01-02 10:33 UTC. Data: `data/kalshi/windows15.csv`.
