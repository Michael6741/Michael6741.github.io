---
type: "rule"
tags: ['rules', 'stocks']
---
# How the stock side learns

Three layers. Every one of them only uses data from before the day it decides ([[Walk-forward test]]).

1. **Self-tuning, every quarter.** Each agent re-picks its settings: the one with the best [[Sharpe ratio]] on all
   history before the quarter. It trades those settings for the quarter. That gives each agent an honest
   [[Out-of-sample test|out-of-sample]] record.
2. **Champion review, every quarter.** One agent is the champion. A challenger replaces it only if, over the last
   10 years of out-of-sample record (at least 3), it:
   - has a higher Sharpe than the champion (by 0.05 or more),
   - has a higher Sharpe in most single calendar years (one crash can't decide it),
   - had a worst drop no bigger than the S&P 500's in that window ([[Drawdown]]),
   - still wins with triple [[Trading costs]] and when trading one day late ([[Execution delay]]),
   - and its settings in general (median of its grid) also win: no lucky setting ([[Parameter sensitivity]]).
   The S&P 500 buy-and-hold agent starts as champion, so the system has to earn every move away from it.
3. **Learning check.** The switching process is judged like an agent too. The Alpaca paper account follows a champion
   other than the S&P 500 only if switching has beaten holding the S&P 500 (Sharpe, last 10 years) in its own replay.

## What can't happen
- No agent can change the crypto bot, and nothing here changes [[Twin Trend]].
- No [[Leverage]], no shorting, paper money only ([[Limits]]).
- Daily results never change anything by themselves. Only the quarterly review does, and every review is written
  down in [[Stock reviews]] so a rejected idea isn't re-tried by accident.

Results: [[Stock brain]] · [[Testing the learning rule]]
