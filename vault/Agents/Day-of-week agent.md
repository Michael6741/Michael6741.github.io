---
type: agent
family: "Calendar"
signal: "in"
paper_value: 7553.13
paper_return: -0.2447
last_365d_return: -0.5981
tests_passed: 0
smart: "no"
db_trades: 195411
db_win_rate: 0.465
updated: "2026-12-18 00:33 UTC"
tags: [agent, calendar, in]
---
# Day-of-week agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] every day except Sunday. Strategy note: [[Day-of-week]]

## Right now (2026-12-17 close)
- Signal: **invested** (BTC 100%)
- Paper account: $7,553.13 from $10,000 (-24.5%) since 2026-12-03
- Same rules over the last 365 days, after costs: -59.8%, worst drop -64.0%, invested 86% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Lesson - Calendar effects are noise]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Day-of-week]]
Lessons for calendar methods: [[Lesson - Few independent cases]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +18.6%/yr, Sharpe 0.59, worst drop -81.9%
- Self-tuning, 2019 on: +11.8%/yr, Sharpe 0.52, worst drop -49.6%

## What the [[Trade database]] says
- 195,411 simulated trades across all its settings and coins; 46% made money, median trade -0.4%
- Won 55% of trades started in a [[Bull market]] vs 38% in a [[Bear market]]
- Calm markets 48% vs wild markets 46% ([[Volatility]])
- Far above the [[50-day moving average]] 48% vs far below 46%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"days": "no_sunday"}` with no add-on, average +0.9%, 48% won, 13500 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **21 of 51** made money (41%), average win +4.1%, average loss -5.3%
- Since 2019: **209 of 414** made money (50%), average win +6.4%, average loss -5.3%
- Live paper: 0 of 2 closed votes made money (one open since 2026-12-13)

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 0 of 6 tests · 2019-2026: +28.1%/yr, Sharpe 0.72, worst drop -81.9%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-13 | out → in | $47,568 |
| 2026-12-12 | in → out | $47,606 |
| 2026-12-06 | out → in | $46,391 |
| 2026-12-05 | in → out | $43,018 |
| 2026-12-02 | start → in | $58,868 |

Family: [[Seasonality]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-17]]
