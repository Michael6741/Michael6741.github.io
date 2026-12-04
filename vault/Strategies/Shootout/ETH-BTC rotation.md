---
type: strategy
family: "Cross-asset"
status: "rejected"
tests_passed: 1
settings: '{"lookback": 30}'
cagr_2019_2026: 0.475
sharpe_2019_2026: 0.91
max_drawdown: -0.73
luck_p: 0.136
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# ETH-BTC rotation

Method 20 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Cross-asset. Settings picked on 2011 to 2018 data: `{"lookback": 30}`.

**Verdict: rejected, passed 1 of 6 tests.**
- Passed: Crash protection
- Failed: Out of sample, Walk-forward, Nearby settings, Triple costs, Luck test

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 47% · Sharpe 0.91 · worst drop -73%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.80 · triple-cost Sharpe 0.63 · one-day-late return 48%/yr
- Luck test p = 0.14 (lower is better, under 0.10 passes) · in the market 100% of the time · 28.8 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -91% | -91% |
| [[Mt. Gox collapse (2014)]] | -83% | -83% |
| [[2018 crypto winter]] | -75% | -84% |
| [[Covid crash (March 2020)]] | -59% | -52% |
| [[2022 Terra-Luna collapse]] | -71% | -76% |
| [[2025-26 bear market]] | -58% | -52% |

## What it taught
Rotating fully between ETH and BTC was too jumpy; a gentle 75/25 tilt (inside Twin Trend) works better.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[ETH-BTC rotation agent]]

Concepts: [[ETH-BTC ratio]] · [[Strength tilt]] · [[Diversification]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - ETH-BTC rotation]] · Indicators: [[Lookback period]] · [[Rate of change]] · [[Overlay (add-on)]]
