---
type: agent
family: "New data"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: 0.1492
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-10 07:34 UTC"
tags: [agent, new-data, out]
---
# Funding-rate guard agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] above its 50-day average, but steps aside when futures funding is in the top 10% of the past year. Strategy note: [[Funding-rate guard]]

## Right now (2026-12-09 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-03
- Same rules over the last 365 days, after costs: +14.9%, worst drop -19.2%, invested 45% of days

## What the research says
Notes about this agent: [[Team agents]] · [[Prediction market]]
Lessons for new data methods: [[Lesson - Combining agents did not beat Twin Trend]] · [[Lesson - Similar past days were a coin flip]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **2 of 11** made money (18%), average win +21.6%, average loss -2.6%
- Since 2019: **38 of 102** made money (37%), average win +16.7%, average loss -4.1%
- Live paper: 0 of 0 closed votes made money

## Team details ([[Team agents]])
- BTC [[Funding rates|funding rate]] now: -0.0011% per 8 hours (data to 2026-12-09)

### Tested from 2020-04-29 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 1.14 | 1.36 |
| Sharpe, triple costs | 0.91 | 1.09 |
| Sharpe, a day late | 1.21 | 1.18 |
| Worst drop | -57.7% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[Team agents]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-09]]
