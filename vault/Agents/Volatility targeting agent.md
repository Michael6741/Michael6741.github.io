---
type: agent
family: "Volatility"
signal: "in"
paper_value: 8916.55
paper_return: -0.1083
last_365d_return: -0.3921
tests_passed: 1
smart: "no"
db_trades: 17076
db_win_rate: 0.158
updated: "2026-12-17 00:33 UTC"
tags: [agent, volatility, in]
---
# Volatility targeting agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Always in [[Bitcoin|BTC]], sized to about 30% yearly volatility. Strategy note: [[Volatility targeting]]

## Right now (2026-12-16 close)
- Signal: **invested** (BTC 37%)
- Paper account: $8,916.55 from $10,000 (-10.8%) since 2026-12-03
- Same rules over the last 365 days, after costs: -39.2%, worst drop -45.6%, invested 100% of days

## What the research says
Notes about this agent: [[Strategy shootout (Dec 2026)]] · [[Lesson - Calm markets were better to hold]] · [[Lesson - Volatility sizing was the most useful add-on]] · [[Smarter agents]] · [[Trade database]] · [[Prediction market]]
Trade database: [[Findings - Volatility targeting]]

## Smarter version ([[Smarter agents]])
Its self-tuning version didn't clear the bar, so it keeps its original settings.
- Original, 2019 on: +24.7%/yr, Sharpe 0.83, worst drop -51.6%
- Self-tuning, 2019 on: +13.7%/yr, Sharpe 0.86, worst drop -24.9%

## What the [[Trade database]] says
- 17,076 simulated trades across all its settings and coins; 16% made money, median trade -1.5%
- Won 25% of trades started in a [[Bull market]] vs 5% in a [[Bear market]]
- Calm markets 26% vs wild markets 14% ([[Volatility]])
- Far above the [[50-day moving average]] 18% vs far below 10%
- Best setting by average trade (100+ trades, gains capped at 200%): `{"tv": 0.6}` with only above the 200-day average, average +3.0%, 15% won, 1423 trades

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: no completed votes (holding since 2010-07-20, +59242.0%)
- Since 2019: no completed votes (holding since 2010-07-20, +59242.0%)
- Live paper: 0 of 0 closed votes made money (one open since 2026-12-02)

## From the research ([[Strategy shootout (Dec 2026)]])
- Passed 1 of 6 tests · 2019-2026: +30.7%/yr, Sharpe 0.97, worst drop -51.6%

## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → in | $58,868 |

Family: [[Volatility]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-16]]
