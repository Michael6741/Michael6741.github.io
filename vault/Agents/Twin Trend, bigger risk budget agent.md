---
type: agent
family: "Simulation-tested"
signal: "out"
paper_value: 9780.42
paper_return: -0.0220
last_365d_return: 0.1901
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2027-01-02 00:33 UTC"
tags: [agent, simulation-tested, out]
---
# Twin Trend, bigger risk budget agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Twin Trend's exact rules with a 100% volatility budget instead of 40%, so it holds full positions far more often. In 800 simulated crypto histories it beat holding [[Bitcoin|BTC]] on risk in 99% of them and made about twice Twin Trend's return, but fell more than 60% at some point in about two out of three of them (Twin Trend: about 1 in 14). The aggressive option. Strategy note: [[Twin Trend, bigger risk budget]]

## Right now (2027-01-01 close)
- Signal: **in cash** (all cash)
- Paper account: $9,780.42 from $10,000 (-2.2%) since 2026-12-04
- Same rules over the last 365 days, after costs: +19.0%, worst drop -21.3%, invested 52% of days

## What the research says
Notes about this agent: [[Simulation lab (Dec 2026)]] · [[2026-12-04 Simulation lab review]] · [[Prediction market]]
Lessons for simulation-tested methods: [[Lesson - One history is one roll of the dice]] · [[Lesson - Slow trend rules survive more worlds]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **7 of 21** made money (33%), average win +7.2%, average loss -2.9%
- Since 2019: **68 of 197** made money (35%), average win +14.0%, average loss -3.2%
- Live paper: 0 of 1 closed votes made money

## Team details ([[Team agents]])

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 1.32 | 1.41 |
| Sharpe, triple costs | 1.10 | 1.16 |
| Sharpe, a day late | 1.17 | 1.23 |
| Worst drop | -50.2% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2027-01-01 | in → out | $47,320 |
| 2026-12-31 | out → in | $49,316 |
| 2026-12-02 | start → out | $58,868 |

Family: [[Simulation lab (Dec 2026)]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2027-01-01]]
