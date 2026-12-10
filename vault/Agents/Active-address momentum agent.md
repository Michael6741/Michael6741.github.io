---
type: agent
family: "On-chain"
signal: "in"
paper_value: 8928.99
paper_return: -0.1071
last_365d_return: -0.2547
tests_passed: 1
smart: "no"
db_trades: 1790
db_win_rate: 0.47
updated: "2026-12-10 07:34 UTC"
tags: [agent, on-chain, in]
---
# Active-address momentum agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] while 30-day active addresses are above their 90-day average. Strategy note: [[Active-address momentum]]

## Right now (2026-12-09 close)
- Signal: **invested** (BTC 100%)
- Paper account: $8,928.99 from $10,000 (-10.7%) since 2026-12-03
- Same rules over the last 365 days, after costs: -25.5%, worst drop -45.9%, invested 37% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Active-address momentum]]
Lessons for on-chain methods: [[Lesson - Great backtests can be fake]] · [[Lesson - Few independent cases]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +37.0%/yr, Sharpe 0.90, worst drop -66.3%
- Self-tuning, 2019 on: +19.7%/yr, Sharpe 0.84, worst drop -33.6%

## What the [[Trade database]] says
- 1,790 simulated trades across all its settings and coins; 47% made money, median trade -0.4%
- Won 57% of trades started in a [[Bull market]] vs 21% in a [[Bear market]]
- Calm markets 49% vs wild markets 49% ([[Volatility]])
- Far above the [[50-day moving average]] 53% vs far below 44%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"fast": 14, "slow": 60}` with no add-on, average +13.7%, 50% won, 119 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **5 of 11** made money (45%), average win +8.1%, average loss -6.4%
- Since 2019: **5 of 12** made money (42%), average win +8.1%, average loss -5.9%
- Live paper: 0 of 0 closed votes made money (one open since 2026-12-02)

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 1 of 6 tests · 2019-2026: +37.0%/yr, Sharpe 0.90, worst drop -66.3%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → in | $58,868 |

Family: [[On-chain data]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-09]]
