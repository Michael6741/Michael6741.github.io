---
type: strategy
family: "Mean reversion"
status: "rejected"
tests_passed: 0
settings: '{"dd": 0.3, "hold": 365}'
cagr_2019_2026: 0.453
sharpe_2019_2026: 0.94
max_drawdown: -0.77
luck_p: 0.319
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Buy after deep crashes

Method 10 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Mean reversion. Settings picked on 2011 to 2018 data: `{"dd": 0.3, "hold": 365}`.

**Verdict: rejected, passed 0 of 6 tests.**
- Passed: none
- Failed: Out of sample, Walk-forward, Nearby settings, Triple costs, Luck test, Crash protection

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 45% · Sharpe 0.94 · worst drop -77%
- Holding Bitcoin over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.93 · triple-cost Sharpe 0.94 · one-day-late return 45%/yr
- Luck test p = 0.32 (lower is better, under 0.10 passes) · in the market 79% of the time · 0.3 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| 2011 bubble burst | -91% | -91% |
| 2014-15 Mt. Gox bear | -83% | -83% |
| 2018 bear | -84% | -84% |
| Mar 2020 Covid crash | -52% | -52% |
| 2022 Luna/FTX bear | -76% | -76% |
| Oct 2025 to now | -32% | -52% |

## What it taught
Dip-buying failed: in crypto, falling prices tend to keep falling.

Compared with: [[Twin Trend]] (what the bot trades)
