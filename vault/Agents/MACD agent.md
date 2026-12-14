---
type: agent
family: "Trend"
signal: "in"
paper_value: 8230.55
paper_return: -0.1769
last_365d_return: -0.2099
tests_passed: 3
smart: "no"
db_trades: 53130
db_win_rate: 0.335
updated: "2026-12-14 00:33 UTC"
tags: [agent, trend, in]
---
# MACD agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] while the MACD line (12/26) is above its 9-day signal line. Strategy note: [[MACD]]

## Right now (2026-12-13 close)
- Signal: **invested** (BTC 100%)
- Paper account: $8,230.55 from $10,000 (-17.7%) since 2026-12-03
- Same rules over the last 365 days, after costs: -21.0%, worst drop -31.7%, invested 49% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - MACD]]
Lessons for trend methods: [[Lesson - Trend following works in crypto]] · [[Lesson - Extra stops added little to a trend filter]] · [[Lesson - Self-tuning rarely beats good fixed settings]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +34.6%/yr, Sharpe 0.93, worst drop -53.1%
- Self-tuning, 2019 on: +19.5%/yr, Sharpe 0.93, worst drop -29.9%

## What the [[Trade database]] says
- 53,130 simulated trades across all its settings and coins; 33% made money, median trade -2.3%
- Won 46% of trades started in a [[Bull market]] vs 19% in a [[Bear market]]
- Calm markets 41% vs wild markets 32% ([[Volatility]])
- Far above the [[50-day moving average]] 34% vs far below 32%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"fast": 50, "signal": 30, "slow": 100}` with no add-on, average +16.2%, 40% won, 872 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **4 of 13** made money (31%), average win +9.1%, average loss -5.4%
- Since 2019: **38 of 103** made money (37%), average win +16.9%, average loss -5.2%
- Live paper: 0 of 1 closed votes made money (one open since 2026-12-12)

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 3 of 6 tests · 2019-2026: +37.1%/yr, Sharpe 0.96, worst drop -53.1%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-12 | out → in | $47,606 |
| 2026-12-04 | in → out | $45,443 |
| 2026-12-02 | start → in | $58,868 |

Family: [[Trend following]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-13]]
