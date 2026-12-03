---
type: strategy
family: "Trend"
status: "weak"
tests_passed: 3
settings: '{"fast": 12, "slow": 26, "signal": 9}'
cagr_2019_2026: 0.371
sharpe_2019_2026: 0.96
max_drawdown: -0.53
luck_p: 0.086
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# MACD

Method 6 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Trend. Settings picked on 2011 to 2018 data: `{"fast": 12, "slow": 26, "signal": 9}`.

**Verdict: weak, passed 3 of 6 tests.**
- Passed: Nearby settings, Luck test, Crash protection
- Failed: Out of sample, Walk-forward, Triple costs

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 37% · Sharpe 0.96 · worst drop -53%
- Holding Bitcoin over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.90 · triple-cost Sharpe 0.77 · one-day-late return 39%/yr
- Luck test p = 0.09 (lower is better, under 0.10 passes) · in the market 51% of the time · 25.8 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| 2011 bubble burst | -80% | -91% |
| 2014-15 Mt. Gox bear | -22% | -83% |
| 2018 bear | -46% | -84% |
| Mar 2020 Covid crash | -4% | -52% |
| 2022 Luna/FTX bear | -44% | -76% |
| Oct 2025 to now | -15% | -52% |

## What it taught
Trend-following works in crypto; momentum over about 3 months was the strongest single price signal.

Compared with: [[Twin Trend]] (what the bot trades)
