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

- Windows on record: 330 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 45 up (YES) / 51 down (NO)
- Last 7 days: 154 up / 176 down (47% up)
- Typical move last 24h: ±0.254%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 09:15–09:30 | $44,571.22 | $44,617.27 | +0.103% | UP |
| 12-18 09:00–09:15 | $44,652.78 | $44,571.22 | -0.183% | DOWN |
| 12-18 08:45–09:00 | $44,560.10 | $44,652.78 | +0.208% | UP |
| 12-18 08:30–08:45 | $44,597.34 | $44,560.10 | -0.084% | DOWN |
| 12-18 08:15–08:30 | $44,726.61 | $44,597.34 | -0.289% | DOWN |
| 12-18 08:00–08:15 | $44,779.94 | $44,726.61 | -0.119% | DOWN |
| 12-18 07:45–08:00 | $44,735.95 | $44,779.94 | +0.098% | UP |
| 12-18 07:30–07:45 | $44,786.68 | $44,735.95 | -0.113% | DOWN |

## ETH

- Windows on record: 330 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 48 up (YES) / 48 down (NO)
- Last 7 days: 167 up / 163 down (51% up)
- Typical move last 24h: ±0.281%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 09:15–09:30 | $1,429.56 | $1,432.00 | +0.171% | UP |
| 12-18 09:00–09:15 | $1,432.52 | $1,429.56 | -0.207% | DOWN |
| 12-18 08:45–09:00 | $1,428.68 | $1,432.52 | +0.269% | UP |
| 12-18 08:30–08:45 | $1,428.11 | $1,428.68 | +0.040% | UP |
| 12-18 08:15–08:30 | $1,429.11 | $1,428.11 | -0.070% | DOWN |
| 12-18 08:00–08:15 | $1,429.92 | $1,429.11 | -0.057% | DOWN |
| 12-18 07:45–08:00 | $1,427.72 | $1,429.92 | +0.154% | UP |
| 12-18 07:30–07:45 | $1,428.38 | $1,427.72 | -0.046% | DOWN |

Updated 2026-12-18 09:33 UTC. Data: `data/kalshi/windows15.csv`.
