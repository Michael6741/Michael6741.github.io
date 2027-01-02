---
type: agent
family: "Candidate"
signal: "out"
paper_value: 9928.4
paper_return: -0.0072
last_365d_return: 0.0988
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2027-01-02 00:33 UTC"
tags: [agent, candidate, out]
---
# Twin Trend + halving filter agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Twin Trend's exact rules, but holds only half its position from 540 days after each halving until the next one. Cleared the bar in the Dec 2026 ideas review; running here as a live test before the owner decides. Strategy note: [[Halving cycle as a filter]]

## Right now (2027-01-01 close)
- Signal: **in cash** (all cash)
- Paper account: $9,928.40 from $10,000 (-0.7%) since 2026-12-04
- Same rules over the last 365 days, after costs: +9.9%, worst drop -8.6%, invested 52% of days

## What the research says
Notes about this agent: [[Ideas inbox review (Dec 2026)]] · [[2026-12-03 Ideas inbox review]] · [[Halving cycle as a filter]] · [[Ideas inbox]] · [[Lesson - Cycle timing cut drawdowns but cost return]] · [[Prediction market]]
Lessons for candidate methods: [[Lesson - Few independent cases]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **7 of 21** made money (33%), average win +2.9%, average loss -1.1%
- Since 2019: **66 of 197** made money (34%), average win +6.7%, average loss -1.3%
- Live paper: 0 of 1 closed votes made money

## Team details ([[Team agents]])

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 1.52 | 1.41 |
| Sharpe, triple costs | 1.28 | 1.16 |
| Sharpe, a day late | 1.35 | 1.23 |
| Worst drop | -21.5% | -36.5% |

**Beat Twin Trend on every test.** It still needs a review before the bot would switch.


## Signal changes (memory)
| Close | Change | [[Bitcoin\|BTC]] price |
|---|---|---|
| 2027-01-01 | in → out | $47,320 |
| 2026-12-31 | out → in | $49,316 |
| 2026-12-03 | start → out | $52,753 |

Family: [[Halving cycle as a filter]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2027-01-01]]
