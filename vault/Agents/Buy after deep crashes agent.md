---
type: agent
family: "Mean reversion"
signal: "out"
paper_value: 9712.72
paper_return: -0.0287
last_365d_return: 0.0189
tests_passed: 0
smart: "yes"
db_trades: 40898
db_win_rate: 0.159
updated: "2026-12-10 06:34 UTC"
tags: [agent, mean-reversion, out]
---
# Buy after deep crashes agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Buys [[Bitcoin|BTC]] after a 30% fall from its 1-year high and holds for a year. Self-tuning: re-picks its settings every January from the trade database; this year dd: 0.3, hold: 365 with 200-day filter + volatility sizing. Strategy note: [[Buy after deep crashes]]

## Right now (2026-12-08 close)
- Signal: **in cash** (all cash)
- Paper account: $9,712.72 from $10,000 (-2.9%) since 2026-12-03
- Same rules over the last 365 days, after costs: +1.9%, worst drop -17.6%, invested 23% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Lesson - Buying dips failed]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Buy after deep crashes]]
Lessons for mean reversion methods: [[Lesson - Fees eat fast trading]]

## Smarter version ([[Smarter agents]])
**Upgraded: this agent now re-tunes itself every January** from all earlier trades in the [[Trade database]]. This year it uses `{"dd": 0.3, "hold": 365}` with 200-day filter + volatility sizing.
- Original, 2019 on: +37.0%/yr, Sharpe 0.84, worst drop -76.7%
- Self-tuning, 2019 on: +31.0%/yr, Sharpe 1.04, worst drop -44.8%

## What the [[Trade database]] says
- 40,898 simulated trades across all its settings and coins; 16% made money, median trade -2.9%
- Won 24% of trades started in a [[Bull market]] vs 8% in a [[Bear market]]
- Calm markets 23% vs wild markets 15% ([[Volatility]])
- Far above the [[50-day moving average]] 16% vs far below 18%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"dd": 0.5, "hold": 90}` with no add-on, average +31.7%, 57% won, 121 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **1 of 1** made money (100%), average win +1.9%
- Since 2019: **5 of 17** made money (29%), average win +72.8%, average loss -3.7%
- Live paper: 0 of 1 closed votes made money

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 0 of 6 tests · 2019-2026: +45.3%/yr, Sharpe 0.94, worst drop -76.7%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-03 | in → out | $52,753 |
| 2026-12-02 | start → in | $58,868 |

Family: [[Mean reversion]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-08]]
