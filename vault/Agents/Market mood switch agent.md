---
type: agent
family: "Team"
signal: "in"
paper_value: 9336.95
paper_return: -0.0663
last_365d_return: -0.0859
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-16 00:33 UTC"
tags: [agent, team, in]
---
# Market mood switch agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Each January, learns which 3 agents did best in bull, bear and sideways markets; each day follows the ones that suit today's mood. Strategy note: [[Market mood switch]]

## Right now (2026-12-15 close)
- Signal: **invested** ([[Bitcoin|BTC]] 33%)
- Paper account: $9,336.95 from $10,000 (-6.6%) since 2026-12-03
- Same rules over the last 365 days, after costs: -8.6%, worst drop -20.5%, invested 75% of days

## What the research says
Notes about this agent: [[Team agents]] · [[Prediction market]]
Lessons for team methods: [[Lesson - Combining agents did not beat Twin Trend]] · [[Lesson - Simpler beat fancier]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **2 of 9** made money (22%), average win +8.8%, average loss -3.2%
- Since 2019: **18 of 92** made money (20%), average win +39.6%, average loss -1.7%
- Live paper: 0 of 1 closed votes made money (one open since 2026-12-12)

## Team details ([[Team agents]])
- Market mood today: **bear** ([[Market regime|market mood]])
- Following now: [[Halving cycle agent|Halving cycle]], [[Moving-average crossover agent|Moving-average crossover]], [[MACD agent|MACD]]

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 1.03 | 1.41 |
| Sharpe, triple costs | 0.81 | 1.16 |
| Sharpe, a day late | 0.94 | 1.23 |
| Worst drop | -49.0% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-12 | out → in | $47,606 |
| 2026-12-04 | in → out | $45,443 |
| 2026-12-03 | out → in | $52,753 |
| 2026-12-02 | start → out | $58,868 |

Family: [[Team agents]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-15]]
