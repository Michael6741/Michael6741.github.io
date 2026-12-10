---
type: agent
family: "New data"
signal: "out"
paper_value: 10000.0
paper_return: 0.0000
last_365d_return: -0.0491
tests_passed: n/a
smart: "no"
db_trades: 0
db_win_rate: 0
updated: "2026-12-10 06:34 UTC"
tags: [agent, new-data, out]
---
# Stablecoin liquidity trend agent

> Written by the bot once per daily close. Paper money only; this agent never trades for the real bot.

**Rule:** Holds [[Bitcoin|BTC]] above its 50-day average, but only while the money parked in stablecoins has grown over the last 60 days (DefiLlama). Strategy note: [[Stablecoin liquidity trend]]

## Right now (2026-12-08 close)
- Signal: **in cash** (all cash)
- Paper account: $10,000.00 from $10,000 (+0.0%) since 2026-12-04
- Same rules over the last 365 days, after costs: -4.9%, worst drop -19.2%, invested 34% of days

## What the research says
Notes about this agent: [[Beat the S&P 500 study (Dec 2026)]] · [[Team agents]] · [[Prediction market]]
Lessons for new data methods: [[Lesson - Combining agents did not beat Twin Trend]] · [[Lesson - Similar past days were a coin flip]]

## Votes that made money
Each vote is one stretch holding a position, from buying to selling, after costs.
- Last 365 days: **2 of 7** made money (29%), average win +5.1%, average loss -2.9%
- Since 2019: **20 of 64** made money (31%), average win +38.1%, average loss -3.5%
- Live paper: 0 of 0 closed votes made money

## Team details ([[Team agents]])

### Tested from 2019-01-01 vs [[Twin Trend]] ([[Walk-forward test]])
| | This agent | Twin Trend |
|---|---|---|
| Sharpe, normal costs | 1.16 | 1.41 |
| Sharpe, triple costs | 1.03 | 1.16 |
| Sharpe, a day late | 1.10 | 1.23 |
| Worst drop | -41.5% | -36.5% |

Did not beat Twin Trend, so the bot does not use it.


## Signal changes (memory)
| Close | Change | BTC price |
|---|---|---|
| 2026-12-02 | start → out | $58,868 |

Family: [[Team agents]] · Compare: [[Twin Trend]] · All agents: [[Agent leaderboard]] · Today: [[2026-12-08]]
