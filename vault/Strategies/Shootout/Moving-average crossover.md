---
type: strategy
family: "Trend"
status: "candidate"
tests_passed: 5
settings: '{"fast": 10, "slow": 50}'
cagr_2019_2026: 0.467
sharpe_2019_2026: 1.08
max_drawdown: -0.55
luck_p: 0.060
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Moving-average crossover

Method 2 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Trend. Settings picked on 2011 to 2018 data: `{"fast": 10, "slow": 50}`.

**Verdict: candidate, passed 5 of 6 tests.**
- Passed: Out of sample, Walk-forward, Triple costs, Luck test, Crash protection
- Failed: Nearby settings

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 47% · Sharpe 1.08 · worst drop -55%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.98 · triple-cost Sharpe 1.02 · one-day-late return 44%/yr
- Luck test p = 0.06 (lower is better, under 0.10 passes) · in the market 54% of the time · 8.8 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -39% | -91% |
| [[Mt. Gox collapse (2014)]] | -55% | -83% |
| [[2018 crypto winter]] | -67% | -84% |
| [[Covid crash (March 2020)]] | -18% | -52% |
| [[2022 Terra-Luna collapse]] | -47% | -76% |
| [[2025-26 bear market]] | -13% | -52% |

## What it taught
Trend-following works in crypto; momentum over about 3 months was the strongest single price signal.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Moving-average crossover agent]]

Concepts: [[Trend following]] · [[Moving average]] · [[Momentum]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Moving-average crossover]] · Indicators: [[Simple moving average]] · [[Moving-average crossover rule]] · [[Crossover]]
