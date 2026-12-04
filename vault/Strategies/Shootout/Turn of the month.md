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
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.98 · triple-cost Sharpe 0.83 · one-day-late return 49%/yr
- Luck test p = 0.07 (lower is better, under 0.10 passes) · in the market 66% of the time · 24.1 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -82% | -91% |
| [[Mt. Gox collapse (2014)]] | -50% | -83% |
| [[2018 crypto winter]] | -79% | -84% |
| [[Covid crash (March 2020)]] | -18% | -52% |
| [[2022 Terra-Luna collapse]] | -46% | -76% |
| [[2025-26 bear market]] | -42% | -52% |

## What it taught
Calendar effects were mostly noise; the halving cycle looked good but four halvings is too few to rule out luck.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Turn of the month agent]]

Concepts: [[Lesson - Calendar effects are noise]] · [[Seasonality]] · [[Bitcoin halving]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Turn of the month]] · Indicators: [[Turn-of-the-month effect]]
