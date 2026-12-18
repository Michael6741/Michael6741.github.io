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

- Windows on record: 326 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 46 up (YES) / 50 down (NO)
- Last 7 days: 152 up / 174 down (47% up)
- Typical move last 24h: ±0.256%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 08:15–08:30 | $44,726.61 | $44,597.34 | -0.289% | DOWN |
| 12-18 08:00–08:15 | $44,779.94 | $44,726.61 | -0.119% | DOWN |
| 12-18 07:45–08:00 | $44,735.95 | $44,779.94 | +0.098% | UP |
| 12-18 07:30–07:45 | $44,786.68 | $44,735.95 | -0.113% | DOWN |
| 12-18 07:15–07:30 | $44,799.21 | $44,786.68 | -0.028% | DOWN |
| 12-18 07:00–07:15 | $44,769.17 | $44,799.21 | +0.067% | UP |
| 12-18 06:45–07:00 | $44,790.26 | $44,769.17 | -0.047% | DOWN |
| 12-18 06:30–06:45 | $44,874.96 | $44,790.26 | -0.189% | DOWN |

## ETH

- Windows on record: 326 (since 2026-12-14 21:00 UTC)
- Last 24 hours: 49 up (YES) / 47 down (NO)
- Last 7 days: 164 up / 162 down (50% up)
- Typical move last 24h: ±0.278%

| Window (UTC) | Target | Final | Move | Result |
|---|---|---|---|---|
| 12-18 08:15–08:30 | $1,429.11 | $1,428.11 | -0.070% | DOWN |
| 12-18 08:00–08:15 | $1,429.92 | $1,429.11 | -0.057% | DOWN |
| 12-18 07:45–08:00 | $1,427.72 | $1,429.92 | +0.154% | UP |
| 12-18 07:30–07:45 | $1,428.38 | $1,427.72 | -0.046% | DOWN |
| 12-18 07:15–07:30 | $1,429.95 | $1,428.38 | -0.110% | DOWN |
| 12-18 07:00–07:15 | $1,427.34 | $1,429.95 | +0.183% | UP |
| 12-18 06:45–07:00 | $1,428.16 | $1,427.34 | -0.057% | DOWN |
| 12-18 06:30–06:45 | $1,431.07 | $1,428.16 | -0.203% | DOWN |

Updated 2026-12-18 08:33 UTC. Data: `data/kalshi/windows15.csv`.
