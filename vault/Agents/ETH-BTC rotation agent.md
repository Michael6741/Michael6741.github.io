---
type: agent
family: "Cross-asset"
signal: "out"
paper_value: 9712.72
paper_return: -0.0287
last_365d_return: -0.1276
tests_passed: 1
smart: "yes"
db_trades: 6434
db_win_rate: 0.437
updated: "2026-12-12 00:33 UTC"
tags: [agent, cross-asset, out]
---
# ETH-BTC rotation agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds whichever of [[Bitcoin|BTC]] or ETH rose more over the last 30 days. Self-tuning: re-picks its settings every January from the trade database; this year lookback: 14 with 200-day filter + volatility sizing. Strategy note: [[ETH-BTC rotation]]

## Right now (2026-12-11 close)
- Signal: **in cash** (all cash)
- Paper account: $9,712.72 from $10,000 (-2.9%) since 2026-12-03
- Same rules over the last 365 days, after costs: -12.8%, worst drop -21.4%, invested 23% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - ETH-BTC rotation]]
Lessons for cross-asset methods: [[Lesson - Everything is correlated in a crash]] · [[Lesson - Altcoins fall harder]]

## Smarter version ([[Smarter agents]])
**Upgraded: this agent now re-tunes itself every January** from all earlier trades in the [[Trade database]]. This year it uses `{"lookback": 14}` with 200-day filter + volatility sizing.
- Original, 2019 on: +40.3%/yr, Sharpe 0.84, worst drop -72.9%
- Self-tuning, 2019 on: +35.8%/yr, Sharpe 1.12, worst drop -34.6%

## What the [[Trade database]] says
- 6,434 simulated trades across all its settings and coins; 44% made money, median trade -0.8%
- Won 49% of trades started in a [[Bull market]] vs 30% in a [[Bear market]]
- Calm markets 36% vs wild markets 52% ([[Volatility]])
- Far above the [[50-day moving average]] 55% vs far below 40%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"lookback": 180}` with only above the 200-day average, average +12.7%, 31% won, 108 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **3 of 10** made money (30%), average win +2.7%, average loss -4.0%
- Since 2019: **106 of 222** made money (48%), average win +5.7%, average loss -2.9%
- Live paper: 0 of 1 closed votes made money

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 1 of 6 tests · 2019-2026: +47.5%/yr, Sharpe 0.91, worst drop -72.9%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-03 | in → out | $52,753 |
| 2026-12-02 | start → in | $58,868 |

Family: [[ETH-BTC ratio]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-11]]
