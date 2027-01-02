---
type: agent
family: "Trend"
signal: "out"
paper_value: 9358.19
paper_return: -0.0642
last_365d_return: -0.1708
tests_passed: 2
smart: "no"
db_trades: 128928
db_win_rate: 0.223
updated: "2027-01-02 00:33 UTC"
tags: [agent, trend, out]
---
# Adaptive moving average (KAMA) agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] while it is above an average that speeds up in trends and slows in chop. Strategy note: [[Adaptive moving average (KAMA)]]

## Right now (2027-01-01 close)
- Signal: **in cash** (all cash)
- Paper account: $9,358.19 from $10,000 (-6.4%) since 2026-12-03
- Same rules over the last 365 days, after costs: -17.1%, worst drop -22.6%, invested 41% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Adaptive moving average (KAMA)]]
Lessons for trend methods: [[Lesson - Trend following works in crypto]] · [[Lesson - Extra stops added little to a trend filter]] · [[Lesson - Self-tuning rarely beats good fixed settings]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +28.5%/yr, Sharpe 0.82, worst drop -63.0%
- Self-tuning, 2019 on: +23.6%/yr, Sharpe 0.87, worst drop -49.4%

## What the [[Trade database]] says
- 128,928 simulated trades across all its settings and coins; 22% made money, median trade -2.1%
- Won 32% of trades started in a [[Bull market]] vs 10% in a [[Bear market]]
- Calm markets 29% vs wild markets 21% ([[Volatility]])
- Far above the [[50-day moving average]] 24% vs far below 18%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"er_n": 40, "slow": 100}` with no add-on, average +4.1%, 19% won, 2877 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **4 of 23** made money (17%), average win +7.1%, average loss -2.3%
- Since 2019: **42 of 159** made money (26%), average win +16.1%, average loss -3.2%
- Live paper: 0 of 2 closed votes made money

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 2 of 6 tests · 2019-2026: +32.3%/yr, Sharpe 0.88, worst drop -63.0%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2027-01-01 | in → out | $47,320 |
| 2026-12-24 | out → in | $49,181 |
| 2026-12-23 | in → out | $47,003 |
| 2026-12-22 | out → in | $47,976 |
| 2026-12-02 | start → out | $58,868 |

Family: [[Trend following]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2027-01-01]]
