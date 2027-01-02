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

- Windows on record: 1754 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.197%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 09:15–09:30 | $46,956.74 | $46,973.90 | +0.036% | UP |
| 01-02 09:00–09:15 | $46,889.29 | $46,956.74 | +0.144% | UP |
| 01-02 08:45–09:00 | $46,796.79 | $46,889.29 | +0.198% | UP |
| 01-02 08:30–08:45 | $46,849.83 | $46,796.79 | -0.113% | DOWN |
| 01-02 08:15–08:30 | $46,853.13 | $46,849.83 | -0.007% | DOWN |
| 01-02 08:00–08:15 | $46,726.72 | $46,853.13 | +0.271% | UP |
| 01-02 07:45–08:00 | $46,824.24 | $46,726.72 | -0.208% | DOWN |
| 01-02 07:30–07:45 | $46,930.42 | $46,824.24 | -0.226% | DOWN |

## ETH

- Windows on record: 1754 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 341 up / 331 down (51% up)
- Typical move last 24h: ±0.213%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 09:15–09:30 | $1,525.03 | $1,525.25 | +0.014% | UP |
| 01-02 09:00–09:15 | $1,522.08 | $1,525.03 | +0.194% | UP |
| 01-02 08:45–09:00 | $1,520.90 | $1,522.08 | +0.078% | UP |
| 01-02 08:30–08:45 | $1,522.07 | $1,520.90 | -0.077% | DOWN |
| 01-02 08:15–08:30 | $1,520.68 | $1,522.07 | +0.091% | UP |
| 01-02 08:00–08:15 | $1,521.00 | $1,520.68 | -0.021% | DOWN |
| 01-02 07:45–08:00 | $1,523.67 | $1,521.00 | -0.175% | DOWN |
| 01-02 07:30–07:45 | $1,526.87 | $1,523.67 | -0.210% | DOWN |

Updated 2027-01-02 09:33 UTC. Data: `data/kalshi/windows15.csv`.
