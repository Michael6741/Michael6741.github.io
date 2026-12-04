---
type: strategy
family: "Calendar"
status: "rejected"
tests_passed: 0
settings: '{"days": "no_sunday"}'
cagr_2019_2026: 0.281
sharpe_2019_2026: 0.72
max_drawdown: -0.82
luck_p: 0.362
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Day-of-week

Method 13 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Calendar. Settings picked on 2011 to 2018 data: `{"days": "no_sunday"}`.

**Verdict: rejected, passed 0 of 6 tests.**
- Passed: none
- Failed: Out of sample, Walk-forward, Nearby settings, Triple costs, Luck test, Crash protection

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 28% · Sharpe 0.72 · worst drop -82%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.72 · triple-cost Sharpe 0.19 · one-day-late return 4%/yr
- Luck test p = 0.36 (lower is better, under 0.10 passes) · in the market 86% of the time · 104.3 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -96% | -91% |
| [[Mt. Gox collapse (2014)]] | -89% | -83% |
| [[2018 crypto winter]] | -83% | -84% |
| [[Covid crash (March 2020)]] | -50% | -52% |
| [[2022 Terra-Luna collapse]] | -78% | -76% |
| [[2025-26 bear market]] | -64% | -52% |

## What it taught
Calendar effects were mostly noise; the halving cycle looked good but four halvings is too few to rule out luck.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Day-of-week agent]]

Concepts: [[Lesson - Calendar effects are noise]] · [[Seasonality]] · [[Bitcoin halving]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Day-of-week]] · Indicators: [[Day-of-week effect]]
