---
type: strategy
family: "Trend"
status: "candidate"
tests_passed: 5
settings: '{"lengths": [10, 20, 50]}'
cagr_2019_2026: 0.388
sharpe_2019_2026: 1.01
max_drawdown: -0.61
luck_p: 0.030
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Multi-length trend vote

Method 5 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Trend. Settings picked on 2011 to 2018 data: `{"lengths": [10, 20, 50]}`.

**Verdict: candidate, passed 5 of 6 tests.**
- Passed: Out of sample, Walk-forward, Nearby settings, Luck test, Crash protection
- Failed: Triple costs

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 39% · Sharpe 1.01 · worst drop -61%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 1.01 · triple-cost Sharpe 0.70 · one-day-late return 40%/yr
- Luck test p = 0.03 (lower is better, under 0.10 passes) · in the market 54% of the time · 96.7 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -50% | -91% |
| [[Mt. Gox collapse (2014)]] | -43% | -83% |
| [[2018 crypto winter]] | -39% | -84% |
| [[Covid crash (March 2020)]] | -18% | -52% |
| [[2022 Terra-Luna collapse]] | -57% | -76% |
| [[2025-26 bear market]] | -13% | -52% |

## What it taught
Trend-following works in crypto; momentum over about 3 months was the strongest single price signal.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Multi-length trend vote agent]]

Concepts: [[Trend following]] · [[Moving average]] · [[Momentum]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Multi-length trend vote]] · Indicators: [[Simple moving average]]
