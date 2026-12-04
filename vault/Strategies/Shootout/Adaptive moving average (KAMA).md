---
type: strategy
family: "Trend"
status: "rejected"
tests_passed: 2
settings: '{"er_n": 20, "slow": 30}'
cagr_2019_2026: 0.323
sharpe_2019_2026: 0.88
max_drawdown: -0.63
luck_p: 0.093
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Adaptive moving average (KAMA)

Method 7 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Trend. Settings picked on 2011 to 2018 data: `{"er_n": 20, "slow": 30}`.

**Verdict: rejected, passed 2 of 6 tests.**
- Passed: Luck test, Crash protection
- Failed: Out of sample, Walk-forward, Nearby settings, Triple costs

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 32% · Sharpe 0.88 · worst drop -63%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.88 · triple-cost Sharpe 0.59 · one-day-late return 22%/yr
- Luck test p = 0.09 (lower is better, under 0.10 passes) · in the market 49% of the time · 38.8 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -65% | -91% |
| [[Mt. Gox collapse (2014)]] | -43% | -83% |
| [[2018 crypto winter]] | -29% | -84% |
| [[Covid crash (March 2020)]] | -15% | -52% |
| [[2022 Terra-Luna collapse]] | -55% | -76% |
| [[2025-26 bear market]] | -26% | -52% |

## What it taught
Trend-following works in crypto; momentum over about 3 months was the strongest single price signal.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Adaptive moving average (KAMA) agent]]

Concepts: [[Trend following]] · [[Moving average]] · [[Momentum]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Adaptive moving average (KAMA)]] · Indicators: [[KAMA indicator]] · [[Efficiency ratio]]
