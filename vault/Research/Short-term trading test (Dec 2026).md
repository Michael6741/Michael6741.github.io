---
type: research
date: 2026-12-03
tags: [research]
---
# Short-term trading test (Dec 2026)

**Question:** can small, fast moves be traded for a profit every day, instead of [[Twin Trend]]'s few long rides?
**Answer: no.** After normal costs, none of 10 classic short-term rules came close to Twin Trend, and none made money on most of the days it traded.

## How it was tested
- 4-hour [[Bitcoin|BTC]] and ETH bars from Coinbase (2017 to 2026-12-03), scored from 2019 on.
- Three cost levels per side: none, 0.05% (best-case low fees) and **0.15% (the bot's normal [[Trading costs|fees and slippage]])**.
- "Days up" is the share of days with a position that ended in profit, at 0.15%.
- Code: `bot/short_term.py`, numbers in `results/short_term.json`.

**For comparison (2019 on):** Twin Trend Sharpe 1.41, +44%/yr, worst drop -37% · holding BTC Sharpe 0.86, +40%/yr, worst drop -77%.

## BTC results
| Rule | Trades/yr | Avg gain per trade before costs | No costs | At 0.15% | Worst drop at 0.15% | Days up |
|---|---|---|---|---|---|---|
| 1-day vs 4-day average crossover | 57 | +0.78% | +44%/yr · Sh 1.07 | **+21%/yr · Sh 0.66** | -67% | 46% |
| Buy after a 5% 4-hour drop, hold 1 day | 8 | +1.30% | +9% · 0.53 | +6% · 0.41 | -29% | 60% |
| Buy after a 3% drop | 28 | +0.56% | +12% · 0.51 | +3% · 0.24 | -51% | 54% |
| Buy after a 2% drop | 57 | +0.32% | +11% · 0.47 | -6% · 0.03 | -58% | 50% |
| Hold tomorrow if today fell | 97 | +0.42% | +38% · 0.96 | +3% · 0.28 | -81% | 51% |
| Hold tomorrow if today rose | 97 | +0.11% | +2% · 0.26 | -24% · -0.43 | -94% | 48% |
| Break above the last day's high | 94 | +0.18% | +10% · 0.44 | -17% · -0.31 | -85% | 43% |
| RSI(14) dip-buying | 16 | 0.00% | -5% · 0.00 | -10% · -0.15 | -62% | 55% |
| Hold 4 hours if the last 4 hours rose | 594 | +0.02% | +2% · 0.27 | -83% · -3.77 | -100% | 32% |
| Best time of day (20:00-00:00 UTC) | 365 | +0.07% | +27% · 1.09 | -58% · -3.33 | -100% | 36% |

ETH told the same story: the crossover was the best at 0.15% (+25%/yr, Sharpe 0.68, worst drop -65%), and the fastest rules were wiped out.

## What it shows
1. **Costs decide everything.** A round trip costs about 0.3%. Rules whose average trade made less than that lost money, however good they looked before costs. The time-of-day rule went from Sharpe 1.09 to -3.33.
2. **No rule wins every day.** The best "days up" was 60%, for a rule that trades only 8 times a year. Fast rules were up on just a third of their days.
3. **Patterns picked after the fact fade.** The best 4-hour slot of 2017-18 still held up before costs, but it was nowhere near enough to pay for trading every day ([[Overfitting]]).
4. **Fast rules don't protect against crashes.** Worst drops of -50% to -100%, against Twin Trend's -37%.
5. **[[Look-ahead bias]] is easy to fall into.** The first run showed "hold tomorrow if today rose" making +1,794% a year. It was a bug: the rule was peeking at the day's close before the day ended. Fixed, it lost 24% a year. Any too-good backtest is a bug until proven otherwise ([[Lesson - Great backtests can be fake]]).

Lessons: [[Lesson - Fees eat fast trading]] · [[Lesson - Great backtests can be fake]] · [[Lesson - Simpler beat fancier]]
Related: [[Team agents]] (the daily vs 4-hour test) · [[Trading costs]] · [[Whipsaw]] · [[Execution delay]]
