---
type: agent
family: "Trend"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: 0.0860
tests_passed: 1
smart: "yes"
db_trades: 179402
db_win_rate: 0.231
updated: "2026-12-11 00:33 UTC"
tags: [agent, trend, out]
---
# Moving-average filter agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] while it is above its 20-day average. Self-tuning: re-picks its settings every January from the trade database; this year n: 40 with volatility sizing. Strategy note: [[Moving-average filter]]

## Right now (2026-12-10 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: +8.6%, worst drop -16.9%, invested 46% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Moving-average filter]]
Lessons for trend methods: [[Lesson - Trend following works in crypto]] · [[Lesson - Extra stops added little to a trend filter]] · [[Lesson - Self-tuning rarely beats good fixed settings]]

## Smarter version ([[Smarter agents]])
**Upgraded: this agent now re-tunes itself every January** from all earlier trades in the [[Trade database]]. This year it uses `{"n": 40}` with volatility sizing.
- Original, 2019 on: +27.5%/yr, Sharpe 0.79, worst drop -65.1%
- Self-tuning, 2019 on: +39.4%/yr, Sharpe 1.24, worst drop -41.0%

## What the [[Trade database]] says
- 179,402 simulated trades across all its settings and coins; 23% made money, median trade -2.0%
- Won 33% of trades started in a [[Bull market]] vs 13% in a [[Bear market]]
- Calm markets 30% vs wild markets 22% ([[Volatility]])
- Far above the [[50-day moving average]] 24% vs far below 21%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"n": 50}` with no add-on, average +4.0%, 20% won, 2916 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **3 of 13** made money (23%), average win +10.3%, average loss -2.0%
- Since 2019: **23 of 90** made money (26%), average win +26.3%, average loss -2.3%
- Live paper: 0 of 0 closed votes made money

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 1 of 6 tests · 2019-2026: +29.2%/yr, Sharpe 0.81, worst drop -65.1%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[Trend following]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-10]]
