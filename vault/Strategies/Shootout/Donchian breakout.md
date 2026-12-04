---
type: strategy
family: "Trend"
status: "weak"
tests_passed: 3
settings: '{"entry": 20, "exit": 10}'
cagr_2019_2026: 0.354
sharpe_2019_2026: 0.97
max_drawdown: -0.58
luck_p: 0.050
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Donchian breakout

Method 3 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Trend. Settings picked on 2011 to 2018 data: `{"entry": 20, "exit": 10}`.

**Verdict: weak, passed 3 of 6 tests.**
- Passed: Nearby settings, Luck test, Crash protection
- Failed: Out of sample, Walk-forward, Triple costs

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 35% · Sharpe 0.97 · worst drop -58%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.97 · triple-cost Sharpe 0.83 · one-day-late return 28%/yr
- Luck test p = 0.05 (lower is better, under 0.10 passes) · in the market 41% of the time · 17.9 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -31% | -91% |
| [[Mt. Gox collapse (2014)]] | -29% | -83% |
| [[2018 crypto winter]] | -32% | -84% |
| [[Covid crash (March 2020)]] | -7% | -52% |
| [[2022 Terra-Luna collapse]] | -49% | -76% |
| [[2025-26 bear market]] | -14% | -52% |

## What it taught
Trend-following works in crypto; momentum over about 3 months was the strongest single price signal.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Donchian breakout agent]]

Concepts: [[Trend following]] · [[Moving average]] · [[Momentum]] · [[Breakout]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Donchian breakout]] · Indicators: [[Donchian channel]]
