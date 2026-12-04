---
type: strategy
family: "Mean reversion"
status: "rejected"
tests_passed: 1
settings: '{"n": 14, "buy": 40}'
cagr_2019_2026: -0.036
sharpe_2019_2026: -0.08
max_drawdown: -0.58
luck_p: 0.864
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# RSI dip-buying in uptrends

Method 8 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Mean reversion. Settings picked on 2011 to 2018 data: `{"n": 14, "buy": 40}`.

**Verdict: rejected, passed 1 of 6 tests.**
- Passed: Crash protection
- Failed: Out of sample, Walk-forward, Nearby settings, Triple costs, Luck test

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return -4% · Sharpe -0.08 · worst drop -58%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe -0.22 · triple-cost Sharpe -0.14 · one-day-late return 1%/yr
- Luck test p = 0.86 (lower is better, under 0.10 passes) · in the market 13% of the time · 4.3 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -42% | -91% |
| [[Mt. Gox collapse (2014)]] | -9% | -83% |
| [[2018 crypto winter]] | -36% | -84% |
| [[Covid crash (March 2020)]] | -1% | -52% |
| [[2022 Terra-Luna collapse]] | -19% | -76% |
| [[2025-26 bear market]] | -13% | -52% |

## What it taught
Dip-buying failed: in crypto, falling prices tend to keep falling.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[RSI dip-buying in uptrends agent]]

Concepts: [[Mean reversion]] · [[Lesson - Buying dips failed]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - RSI dip-buying in uptrends]] · Indicators: [[RSI indicator]]
