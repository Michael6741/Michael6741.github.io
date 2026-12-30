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

- Windows on record: 1470 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 347 up / 325 down (52% up)
- Typical move last 24h: ±0.174%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 08:15–08:30 | $48,539.68 | $48,651.60 | +0.231% | UP |
| 12-30 08:00–08:15 | $48,558.64 | $48,539.68 | -0.039% | DOWN |
| 12-30 07:45–08:00 | $48,638.90 | $48,558.64 | -0.165% | DOWN |
| 12-30 07:30–07:45 | $48,479.21 | $48,638.90 | +0.329% | UP |
| 12-30 07:15–07:30 | $48,573.12 | $48,479.21 | -0.193% | DOWN |
| 12-30 07:00–07:15 | $48,613.45 | $48,573.12 | -0.083% | DOWN |
| 12-30 06:45–07:00 | $48,564.21 | $48,613.45 | +0.101% | UP |
| 12-30 06:30–06:45 | $48,707.05 | $48,564.21 | -0.293% | DOWN |

## ETH

- Windows on record: 1470 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 350 up / 322 down (52% up)
- Typical move last 24h: ±0.185%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-30 08:15–08:30 | $1,572.34 | $1,573.88 | +0.098% | UP |
| 12-30 08:00–08:15 | $1,572.90 | $1,572.34 | -0.036% | DOWN |
| 12-30 07:45–08:00 | $1,575.06 | $1,572.90 | -0.137% | DOWN |
| 12-30 07:30–07:45 | $1,566.25 | $1,575.06 | +0.562% | UP |
| 12-30 07:15–07:30 | $1,568.90 | $1,566.25 | -0.169% | DOWN |
| 12-30 07:00–07:15 | $1,570.39 | $1,568.90 | -0.095% | DOWN |
| 12-30 06:45–07:00 | $1,570.45 | $1,570.39 | -0.004% | DOWN |
| 12-30 06:30–06:45 | $1,577.91 | $1,570.45 | -0.473% | DOWN |

Updated 2026-12-30 08:33 UTC. Data: `data/kalshi/windows15.csv`.
