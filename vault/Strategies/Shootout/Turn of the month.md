---
type: strategy
family: "Calendar"
status: "weak"
tests_passed: 4
settings: '{"k": 10}'
cagr_2019_2026: 0.431
sharpe_2019_2026: 0.98
max_drawdown: -0.56
luck_p: 0.073
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Turn of the month

Method 15 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Calendar. Settings picked on 2011 to 2018 data: `{"k": 10}`.

**Verdict: weak, passed 4 of 6 tests.**
- Passed: Out of sample, Walk-forward, Luck test, Crash protection
- Failed: Nearby settings, Triple costs

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 43% · Sharpe 0.98 · worst drop -56%
- Holding Bitcoin over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.98 · triple-cost Sharpe 0.83 · one-day-late return 49%/yr
- Luck test p = 0.07 (lower is better, under 0.10 passes) · in the market 66% of the time · 24.1 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| 2011 bubble burst | -82% | -91% |
| 2014-15 Mt. Gox bear | -50% | -83% |
| 2018 bear | -79% | -84% |
| Mar 2020 Covid crash | -18% | -52% |
| 2022 Luna/FTX bear | -46% | -76% |
| Oct 2025 to now | -42% | -52% |

## What it taught
Calendar effects were mostly noise; the halving cycle looked good but four halvings is too few to rule out luck.

Compared with: [[Twin Trend]] (what the bot trades)
