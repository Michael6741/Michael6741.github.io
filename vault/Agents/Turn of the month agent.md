---
type: agent
family: "Calendar"
signal: "in"
paper_value: 8970.89
paper_return: -0.1029
last_365d_return: -0.4928
tests_passed: 4
smart: "no"
db_trades: 47804
db_win_rate: 0.476
updated: "2026-12-24 00:33 UTC"
tags: [agent, calendar, in]
---
# Turn of the month agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] in the first and last 10 days of each month. Strategy note: [[Turn of the month]]

## Right now (2026-12-23 close)
- Signal: **invested** (BTC 100%)
- Paper account: $8,970.89 from $10,000 (-10.3%) since 2026-12-03
- Same rules over the last 365 days, after costs: -49.3%, worst drop -58.4%, invested 66% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Lesson - Calendar effects are noise]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Turn of the month]]
Lessons for calendar methods: [[Lesson - Few independent cases]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +32.6%/yr, Sharpe 0.83, worst drop -55.6%
- Self-tuning, 2019 on: +5.8%/yr, Sharpe 0.34, worst drop -59.3%

## What the [[Trade database]] says
- 47,804 simulated trades across all its settings and coins; 48% made money, median trade -0.4%
- Won 60% of trades started in a [[Bull market]] vs 35% in a [[Bear market]]
- Calm markets 50% vs wild markets 49% ([[Volatility]])
- Far above the [[50-day moving average]] 54% vs far below 48%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"k": 10}` with no add-on, average +3.4%, 46% won, 3102 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **4 of 11** made money (36%), average win +4.8%, average loss -12.1%
- Since 2019: **52 of 95** made money (55%), average win +12.5%, average loss -8.1%
- Live paper: 0 of 1 closed votes made money (one open since 2026-12-21)

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 4 of 6 tests · 2019-2026: +43.0%/yr, Sharpe 0.98, worst drop -55.6%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-21 | out → in | $44,996 |
| 2026-12-10 | in → out | $46,884 |
| 2026-12-02 | start → in | $58,868 |

Family: [[Seasonality]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-23]]
