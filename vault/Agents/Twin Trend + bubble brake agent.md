---
type: agent
family: "Simulation-tested"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: -0.0265
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-11 00:33 UTC"
tags: [agent, simulation-tested, out]
---
# Twin Trend + bubble brake agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Twin Trend with a slower 100-day trend, holding only half its position while [[Bitcoin|BTC]] is more than 3x its 200-day average (blow-off tops end in crashes). Smallest drops of any rule in the simulation lab and in 2019-2026. Strategy note: [[Twin Trend + bubble brake]]

## Right now (2026-12-10 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-04
- Same rules over the last 365 days, after costs: -2.7%, worst drop -17.0%, invested 37% of days

## What the research says
Notes about this agent: [[Simulation lab (Dec 2026)]] · [[2026-12-04 Simulation lab review]] · [[Prediction market]]
Lessons for simulation-tested methods: [[Lesson - One history is one roll of the dice]] · [[Lesson - Slow trend rules survive more worlds]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **3 of 13** made money (23%), average win +8.6%, average loss -2.2%
- Since 2019: **40 of 148** made money (27%), average win +14.0%, average loss -2.2%
- Live paper: 0 of 0 closed votes made money

## Team details ([[Team agents]])

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 1.21 | 1.41 |
| Sharpe, triple costs | 0.98 | 1.16 |
| Sharpe, a day late | 1.10 | 1.23 |
| Worst drop | -34.2% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[Simulation lab (Dec 2026)]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-10]]
