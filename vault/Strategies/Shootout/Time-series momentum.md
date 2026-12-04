---
type: strategy
family: "Trend"
status: "weak"
tests_passed: 4
settings: '{"lookback": 14}'
cagr_2019_2026: 0.556
sharpe_2019_2026: 1.24
max_drawdown: -0.50
luck_p: 0.007
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Time-series momentum

Method 4 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Trend. Settings picked on 2011 to 2018 data: `{"lookback": 14}`.

**Verdict: weak, passed 4 of 6 tests.**
- Passed: Out of sample, Walk-forward, Luck test, Crash protection
- Failed: Nearby settings, Triple costs

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 56% · Sharpe 1.24 · worst drop -50%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 1.03 · triple-cost Sharpe 0.92 · one-day-late return 41%/yr
- Luck test p = 0.01 (lower is better, under 0.10 passes) · in the market 55% of the time · 44.5 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -65% | -91% |
| [[Mt. Gox collapse (2014)]] | -31% | -83% |
| [[2018 crypto winter]] | -52% | -84% |
| [[Covid crash (March 2020)]] | -7% | -52% |
| [[2022 Terra-Luna collapse]] | -47% | -76% |
| [[2025-26 bear market]] | +1% | -52% |

## What it taught
Trend-following works in crypto; momentum over about 3 months was the strongest single price signal.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Time-series momentum agent]]

Concepts: [[Trend following]] · [[Moving average]] · [[Momentum]] · [[Momentum]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Time-series momentum]] · Indicators: [[Lookback period]] · [[Rate of change]]
