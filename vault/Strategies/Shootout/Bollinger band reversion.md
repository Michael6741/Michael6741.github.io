---
type: strategy
family: "Mean reversion"
status: "rejected"
tests_passed: 1
settings: '{"n": 20, "k": 2.5}'
cagr_2019_2026: 0.068
sharpe_2019_2026: 0.38
max_drawdown: -0.46
luck_p: 0.389
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Bollinger band reversion

Method 9 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Mean reversion. Settings picked on 2011 to 2018 data: `{"n": 20, "k": 2.5}`.

**Verdict: rejected, passed 1 of 6 tests.**
- Passed: Crash protection
- Failed: Out of sample, Walk-forward, Nearby settings, Triple costs, Luck test

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 7% · Sharpe 0.38 · worst drop -46%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.38 · triple-cost Sharpe 0.32 · one-day-late return 8%/yr
- Luck test p = 0.39 (lower is better, under 0.10 passes) · in the market 11% of the time · 5.7 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | +16% | -91% |
| [[Mt. Gox collapse (2014)]] | -63% | -83% |
| [[2018 crypto winter]] | -20% | -84% |
| [[Covid crash (March 2020)]] | -44% | -52% |
| [[2022 Terra-Luna collapse]] | -7% | -76% |
| [[2025-26 bear market]] | -17% | -52% |

## What it taught
Dip-buying failed: in crypto, falling prices tend to keep falling.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Bollinger band reversion agent]]

Concepts: [[Mean reversion]] · [[Lesson - Buying dips failed]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Bollinger band reversion]] · Indicators: [[Bollinger Bands]] · [[Standard deviation]]
