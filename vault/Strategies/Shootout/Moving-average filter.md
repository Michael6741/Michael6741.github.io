---
type: strategy
family: "Trend"
status: "rejected"
tests_passed: 1
settings: '{"n": 20}'
cagr_2019_2026: 0.292
sharpe_2019_2026: 0.81
max_drawdown: -0.65
luck_p: 0.116
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Moving-average filter

Method 1 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Trend. Settings picked on 2011 to 2018 data: `{"n": 20}`.

**Verdict: rejected, passed 1 of 6 tests.**
- Passed: Crash protection
- Failed: Out of sample, Walk-forward, Nearby settings, Triple costs, Luck test

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 29% · Sharpe 0.81 · worst drop -65%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.78 · triple-cost Sharpe 0.50 · one-day-late return 35%/yr
- Luck test p = 0.12 (lower is better, under 0.10 passes) · in the market 54% of the time · 42.9 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -57% | -91% |
| [[Mt. Gox collapse (2014)]] | -36% | -83% |
| [[2018 crypto winter]] | -21% | -84% |
| [[Covid crash (March 2020)]] | -15% | -52% |
| [[2022 Terra-Luna collapse]] | -53% | -76% |
| [[2025-26 bear market]] | -11% | -52% |

## What it taught
Trend-following works in crypto; momentum over about 3 months was the strongest single price signal.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Moving-average filter agent]]

Concepts: [[Trend following]] · [[Moving average]] · [[Momentum]] · [[50-day moving average]] · [[200-day moving average]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Moving-average filter]] · Indicators: [[Simple moving average]] · [[Lookback period]] · [[Overlay (add-on)]]
