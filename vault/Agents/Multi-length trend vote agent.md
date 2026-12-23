---
type: agent
family: "Trend"
signal: "in"
paper_value: 9704.54
paper_return: -0.0295
last_365d_return: -0.0063
tests_passed: 5
smart: "no"
db_trades: 100596
db_win_rate: 0.146
updated: "2026-12-23 00:33 UTC"
tags: [agent, trend, in]
---
# Multi-length trend vote agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds a third of the account in [[Bitcoin|BTC]] for each of its 10, 20 and 50-day averages it is above. Strategy note: [[Multi-length trend vote]]

## Right now (2026-12-22 close)
- Signal: **invested** (BTC 67%)
- Paper account: $9,704.54 from $10,000 (-3.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: -0.6%, worst drop -17.1%, invested 61% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Multi-length trend vote]]
Lessons for trend methods: [[Lesson - Trend following works in crypto]] · [[Lesson - Extra stops added little to a trend filter]] · [[Lesson - Self-tuning rarely beats good fixed settings]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +36.8%/yr, Sharpe 0.99, worst drop -61.3%
- Self-tuning, 2019 on: +28.5%/yr, Sharpe 1.03, worst drop -47.6%

## What the [[Trade database]] says
- 100,596 simulated trades across all its settings and coins; 15% made money, median trade -1.2%
- Won 27% of trades started in a [[Bull market]] vs 6% in a [[Bear market]]
- Calm markets 22% vs wild markets 14% ([[Volatility]])
- Far above the [[50-day moving average]] 20% vs far below 11%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"lengths": [20, 50, 100]}` with only above the 200-day average, average +3.5%, 15% won, 1742 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **3 of 24** made money (12%), average win +10.2%, average loss -1.3%
- Since 2019: **26 of 162** made money (16%), average win +31.2%, average loss -2.0%
- Live paper: 0 of 2 closed votes made money (one open since 2026-12-22)

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 5 of 6 tests · 2019-2026: +38.8%/yr, Sharpe 1.01, worst drop -61.3%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-22 | out → in | $47,976 |
| 2026-12-21 | in → out | $44,996 |
| 2026-12-19 | out → in | $47,045 |
| 2026-12-14 | in → out | $45,703 |
| 2026-12-12 | out → in | $47,606 |

Family: [[Trend following]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-22]]
