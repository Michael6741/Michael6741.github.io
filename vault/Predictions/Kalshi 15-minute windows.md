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

- Windows on record: 470 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 52 up (YES) / 44 down (NO)
- Last 7 days: 226 up / 244 down (48% up)
- Typical move last 24h: ±0.179%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 20:15–20:30 | $46,893.76 | $46,957.80 | +0.137% | UP |
| 12-19 20:00–20:15 | $46,878.33 | $46,893.76 | +0.033% | UP |
| 12-19 19:45–20:00 | $47,001.88 | $46,878.33 | -0.263% | DOWN |
| 12-19 19:30–19:45 | $46,995.68 | $47,001.88 | +0.013% | UP |
| 12-19 19:15–19:30 | $46,888.19 | $46,995.68 | +0.229% | UP |
| 12-19 19:00–19:15 | $46,821.77 | $46,888.19 | +0.142% | UP |
| 12-19 18:45–19:00 | $46,776.89 | $46,821.77 | +0.096% | UP |
| 12-19 18:30–18:45 | $46,699.38 | $46,776.89 | +0.166% | UP |

## ETH

- Windows on record: 470 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 50 up (YES) / 46 down (NO)
- Last 7 days: 240 up / 230 down (51% up)
- Typical move last 24h: ±0.236%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-19 20:15–20:30 | $1,543.25 | $1,546.12 | +0.186% | UP |
| 12-19 20:00–20:15 | $1,542.66 | $1,543.25 | +0.038% | UP |
| 12-19 19:45–20:00 | $1,547.76 | $1,542.66 | -0.330% | DOWN |
| 12-19 19:30–19:45 | $1,548.91 | $1,547.76 | -0.074% | DOWN |
| 12-19 19:15–19:30 | $1,546.67 | $1,548.91 | +0.145% | UP |
| 12-19 19:00–19:15 | $1,543.50 | $1,546.67 | +0.205% | UP |
| 12-19 18:45–19:00 | $1,539.24 | $1,543.50 | +0.277% | UP |
| 12-19 18:30–18:45 | $1,537.70 | $1,539.24 | +0.100% | UP |

Updated 2026-12-19 20:33 UTC. Data: `data/kalshi/windows15.csv`.
