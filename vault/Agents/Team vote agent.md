---
type: agent
family: "Team"
signal: "in"
paper_value: 9975.54
paper_return: -0.0024
last_365d_return: -0.0954
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-04 00:38 UTC"
tags: [agent, team, in]
---
# Team vote agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Each month, follows the 8 agents with the best Sharpe over the past year, weighted by that Sharpe. Strategy note: [[Team vote]]

## Right now (2026-12-02 close)
- Signal: **invested** ([[Bitcoin|BTC]] 15%)
- Paper account: $9,975.54 from $10,000 (-0.2%) since 2026-12-03
- Same rules over the last 365 days, after costs: -9.5%, worst drop -10.7%, invested 76% of days

## What the research says
Notes about this agent: [[Team agents]]
Lessons for team methods: [[Lesson - Combining agents did not beat Twin Trend]] · [[Lesson - Simpler beat fancier]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **2 of 4** made money (50%), average win +0.8%, average loss -3.8%
- Since 2019: **75 of 144** made money (52%), average win +6.5%, average loss -3.1%
- Live paper: 0 of 0 closed votes made money (one open since 2026-12-02)

## Team details ([[Team agents]])
- Following now: [[Time-series momentum agent|Time-series momentum]] (32%), [[Moving-average filter agent|Moving-average filter]] (27%), [[MACD agent|MACD]] (15%), [[Buy after deep crashes agent|Buy after deep crashes]] (11%), [[Moving-average crossover agent|Moving-average crossover]] (11%), [[Multi-length trend vote agent|Multi-length trend vote]] (4%)

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 0.95 | 1.41 |
| Sharpe, triple costs | 0.76 | 1.16 |
| Sharpe, a day late | 0.87 | 1.23 |
| Worst drop | -45.4% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → in | $58,868 |

Family: [[Team agents]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-02]]
