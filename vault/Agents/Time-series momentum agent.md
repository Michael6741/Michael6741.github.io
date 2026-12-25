---
type: agent
family: "Trend"
signal: "in"
paper_value: 9657.84
paper_return: -0.0342
last_365d_return: 0.1087
tests_passed: 4
smart: "no"
db_trades: 110842
db_win_rate: 0.292
updated: "2026-12-25 00:33 UTC"
tags: [agent, trend, in]
---
# Time-series momentum agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] while it is up over the last 14 days. Strategy note: [[Time-series momentum]]

## Right now (2026-12-24 close)
- Signal: **invested** (BTC 100%)
- Paper account: $9,657.84 from $10,000 (-3.4%) since 2026-12-03
- Same rules over the last 365 days, after costs: +10.9%, worst drop -17.6%, invested 44% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Time-series momentum]]
Lessons for trend methods: [[Lesson - Trend following works in crypto]] · [[Lesson - Extra stops added little to a trend filter]] · [[Lesson - Self-tuning rarely beats good fixed settings]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +52.4%/yr, Sharpe 1.21, worst drop -50.3%
- Self-tuning, 2019 on: +29.9%/yr, Sharpe 1.02, worst drop -50.0%

## What the [[Trade database]] says
- 110,842 simulated trades across all its settings and coins; 29% made money, median trade -1.8%
- Won 38% of trades started in a [[Bull market]] vs 20% in a [[Bear market]]
- Calm markets 35% vs wild markets 28% ([[Volatility]])
- Far above the [[50-day moving average]] 29% vs far below 29%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"lookback": 365}` with volatility sizing, average +4.6%, 33% won, 799 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **7 of 23** made money (30%), average win +6.7%, average loss -2.1%
- Since 2019: **60 of 178** made money (34%), average win +13.6%, average loss -3.0%
- Live paper: 0 of 2 closed votes made money (one open since 2026-12-24)

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 4 of 6 tests · 2019-2026: +55.6%/yr, Sharpe 1.24, worst drop -50.3%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-24 | out → in | $49,181 |
| 2026-12-23 | in → out | $47,003 |
| 2026-12-22 | out → in | $47,976 |
| 2026-12-21 | in → out | $44,996 |
| 2026-12-18 | out → in | $45,697 |

Family: [[Trend following]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-24]]
