---
type: agent
family: "Trend"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: -0.0647
tests_passed: 3
smart: "no"
db_trades: 79196
db_win_rate: 0.391
updated: "2026-12-04 00:38 UTC"
tags: [agent, trend, out]
---
# Donchian breakout agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Buys [[Bitcoin|BTC]] on a 20-day high, sells on a 10-day low. Strategy note: [[Donchian breakout]]

## Right now (2026-12-02 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: -6.5%, worst drop -17.4%, invested 33% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Smarter agents]] · [[Trade database]]
Trade database: [[Findings - Donchian breakout]]
Lessons for trend methods: [[Lesson - Trend following works in crypto]] · [[Lesson - Extra stops added little to a trend filter]] · [[Lesson - Self-tuning rarely beats good fixed settings]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +31.8%/yr, Sharpe 0.92, worst drop -58.5%
- Self-tuning, 2019 on: +23.1%/yr, Sharpe 1.05, worst drop -36.8%

## What the [[Trade database]] says
- 79,196 simulated trades across all its settings and coins; 39% made money, median trade -1.9%
- Won 48% of trades started in a [[Bull market]] vs 18% in a [[Bear market]]
- Calm markets 45% vs wild markets 39% ([[Volatility]])
- Far above the [[50-day moving average]] 40% vs far below 28%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"entry": 100, "exit": 50}` with no add-on, average +18.7%, 43% won, 368 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **3 of 9** made money (33%), average win +5.6%, average loss -3.7%
- Since 2019: **28 of 71** made money (39%), average win +19.0%, average loss -5.5%
- Live paper: 0 of 0 closed votes made money

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 3 of 6 tests · 2019-2026: +35.4%/yr, Sharpe 0.97, worst drop -58.5%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[Trend following]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-02]]
