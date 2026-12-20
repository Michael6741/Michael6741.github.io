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

- Windows on record: 522 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 250 up / 272 down (48% up)
- Typical move last 24h: ±0.137%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 09:15–09:30 | $46,389.30 | $46,474.99 | +0.185% | UP |
| 12-20 09:00–09:15 | $46,545.55 | $46,389.30 | -0.336% | DOWN |
| 12-20 08:45–09:00 | $46,532.18 | $46,545.55 | +0.029% | UP |
| 12-20 08:30–08:45 | $46,563.15 | $46,532.18 | -0.067% | DOWN |
| 12-20 08:15–08:30 | $46,607.60 | $46,563.15 | -0.095% | DOWN |
| 12-20 08:00–08:15 | $46,528.29 | $46,607.60 | +0.171% | UP |
| 12-20 07:45–08:00 | $46,508.76 | $46,528.29 | +0.042% | UP |
| 12-20 07:30–07:45 | $46,425.22 | $46,508.76 | +0.180% | UP |

## ETH

- Windows on record: 522 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 51 up (YES) / 45 down (NO)
- Last 7 days: 269 up / 253 down (52% up)
- Typical move last 24h: ±0.168%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-20 09:15–09:30 | $1,546.29 | $1,550.65 | +0.282% | UP |
| 12-20 09:00–09:15 | $1,550.93 | $1,546.29 | -0.299% | DOWN |
| 12-20 08:45–09:00 | $1,550.61 | $1,550.93 | +0.021% | UP |
| 12-20 08:30–08:45 | $1,549.76 | $1,550.61 | +0.055% | UP |
| 12-20 08:15–08:30 | $1,551.70 | $1,549.76 | -0.125% | DOWN |
| 12-20 08:00–08:15 | $1,550.24 | $1,551.70 | +0.094% | UP |
| 12-20 07:45–08:00 | $1,548.12 | $1,550.24 | +0.137% | UP |
| 12-20 07:30–07:45 | $1,543.02 | $1,548.12 | +0.331% | UP |

Updated 2026-12-20 09:34 UTC. Data: `data/kalshi/windows15.csv`.
