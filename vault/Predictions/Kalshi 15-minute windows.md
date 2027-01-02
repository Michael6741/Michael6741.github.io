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

- Windows on record: 1750 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 44 up (YES) / 52 down (NO)
- Last 7 days: 332 up / 340 down (49% up)
- Typical move last 24h: ±0.196%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 08:15–08:30 | $46,853.13 | $46,849.83 | -0.007% | DOWN |
| 01-02 08:00–08:15 | $46,726.72 | $46,853.13 | +0.271% | UP |
| 01-02 07:45–08:00 | $46,824.24 | $46,726.72 | -0.208% | DOWN |
| 01-02 07:30–07:45 | $46,930.42 | $46,824.24 | -0.226% | DOWN |
| 01-02 07:15–07:30 | $46,916.44 | $46,930.42 | +0.030% | UP |
| 01-02 07:00–07:15 | $46,877.09 | $46,916.44 | +0.084% | UP |
| 01-02 06:45–07:00 | $46,842.97 | $46,877.09 | +0.073% | UP |
| 01-02 06:30–06:45 | $46,936.59 | $46,842.97 | -0.200% | DOWN |

## ETH

- Windows on record: 1750 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 340 up / 332 down (51% up)
- Typical move last 24h: ±0.215%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 01-02 08:15–08:30 | $1,520.68 | $1,522.07 | +0.091% | UP |
| 01-02 08:00–08:15 | $1,521.00 | $1,520.68 | -0.021% | DOWN |
| 01-02 07:45–08:00 | $1,523.67 | $1,521.00 | -0.175% | DOWN |
| 01-02 07:30–07:45 | $1,526.87 | $1,523.67 | -0.210% | DOWN |
| 01-02 07:15–07:30 | $1,525.41 | $1,526.87 | +0.096% | UP |
| 01-02 07:00–07:15 | $1,524.93 | $1,525.41 | +0.032% | UP |
| 01-02 06:45–07:00 | $1,522.97 | $1,524.93 | +0.129% | UP |
| 01-02 06:30–06:45 | $1,527.74 | $1,522.97 | -0.312% | DOWN |

Updated 2027-01-02 08:34 UTC. Data: `data/kalshi/windows15.csv`.
