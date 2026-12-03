---
type: strategy
family: "Calendar"
status: "candidate"
tests_passed: 5
settings: '{"before": 365, "after": 365}'
cagr_2019_2026: 0.531
sharpe_2019_2026: 1.14
max_drawdown: -0.61
luck_p: 0.163
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Halving cycle

Method 14 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Calendar. Settings picked on 2011 to 2018 data: `{"before": 365, "after": 365}`.

**Verdict: candidate, passed 5 of 6 tests.**
- Passed: Out of sample, Walk-forward, Nearby settings, Triple costs, Crash protection
- Failed: Luck test

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 53% · Sharpe 1.14 · worst drop -61%
- Holding Bitcoin over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 1.14 · triple-cost Sharpe 1.14 · one-day-late return 51%/yr
- Luck test p = 0.16 (lower is better, under 0.10 passes) · in the market 54% of the time · 0.5 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| 2011 bubble burst | +0% | -91% |
| 2014-15 Mt. Gox bear | +0% | -83% |
| 2018 bear | +0% | -84% |
| Mar 2020 Covid crash | -52% | -52% |
| 2022 Luna/FTX bear | +0% | -76% |
| Oct 2025 to now | +0% | -52% |

## What it taught
Calendar effects were mostly noise; the halving cycle looked good but four halvings is too few to rule out luck.

Compared with: [[Twin Trend]] (what the bot trades)
