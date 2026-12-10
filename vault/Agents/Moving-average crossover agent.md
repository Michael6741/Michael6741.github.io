---
type: agent
family: "Trend"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: 0.0151
tests_passed: 5
smart: "no"
db_trades: 99642
db_win_rate: 0.288
updated: "2026-12-10 06:34 UTC"
tags: [agent, trend, out]
---
# Moving-average crossover agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] while its 10-day average is above its 50-day average. Strategy note: [[Moving-average crossover]]

## Right now (2026-12-08 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: +1.5%, worst drop -19.8%, invested 49% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Moving-average crossover]]
Lessons for trend methods: [[Lesson - Trend following works in crypto]] · [[Lesson - Extra stops added little to a trend filter]] · [[Lesson - Self-tuning rarely beats good fixed settings]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +45.3%/yr, Sharpe 1.08, worst drop -54.9%
- Self-tuning, 2019 on: +16.8%/yr, Sharpe 0.68, worst drop -66.6%

## What the [[Trade database]] says
- 99,642 simulated trades across all its settings and coins; 29% made money, median trade -3.1%
- Won 42% of trades started in a [[Bull market]] vs 11% in a [[Bear market]]
- Calm markets 38% vs wild markets 27% ([[Volatility]])
- Far above the [[50-day moving average]] 30% vs far below 21%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"fast": 20, "slow": 100}` with no add-on, average +12.1%, 35% won, 577 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **2 of 5** made money (40%), average win +10.2%, average loss -5.7%
- Since 2019: **16 of 35** made money (46%), average win +47.3%, average loss -8.8%
- Live paper: 0 of 0 closed votes made money

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 5 of 6 tests · 2019-2026: +46.7%/yr, Sharpe 1.08, worst drop -54.9%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[Trend following]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-08]]
