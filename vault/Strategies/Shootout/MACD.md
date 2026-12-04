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
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.90 · triple-cost Sharpe 0.77 · one-day-late return 39%/yr
- Luck test p = 0.09 (lower is better, under 0.10 passes) · in the market 51% of the time · 25.8 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -80% | -91% |
| [[Mt. Gox collapse (2014)]] | -22% | -83% |
| [[2018 crypto winter]] | -46% | -84% |
| [[Covid crash (March 2020)]] | -4% | -52% |
| [[2022 Terra-Luna collapse]] | -44% | -76% |
| [[2025-26 bear market]] | -15% | -52% |

## What it taught
Trend-following works in crypto; momentum over about 3 months was the strongest single price signal.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[MACD agent]]

Concepts: [[Trend following]] · [[Moving average]] · [[Momentum]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - MACD]] · Indicators: [[Exponential moving average]] · [[MACD indicator]] · [[Crossover]]
