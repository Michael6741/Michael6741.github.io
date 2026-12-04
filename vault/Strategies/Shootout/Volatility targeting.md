---
type: strategy
family: "Volatility"
status: "rejected"
tests_passed: 1
settings: '{"tv": 0.3}'
cagr_2019_2026: 0.307
sharpe_2019_2026: 0.97
max_drawdown: -0.52
luck_p: 0.256
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Volatility targeting

Method 11 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Volatility. Settings picked on 2011 to 2018 data: `{"tv": 0.3}`.

**Verdict: rejected, passed 1 of 6 tests.**
- Passed: Crash protection
- Failed: Out of sample, Walk-forward, Nearby settings, Triple costs, Luck test

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 31% · Sharpe 0.97 · worst drop -52%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.97 · triple-cost Sharpe 0.91 · one-day-late return 31%/yr
- Luck test p = 0.26 (lower is better, under 0.10 passes) · in the market 58% of the time · 350.9 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -38% | -91% |
| [[Mt. Gox collapse (2014)]] | -54% | -83% |
| [[2018 crypto winter]] | -50% | -84% |
| [[Covid crash (March 2020)]] | -30% | -52% |
| [[2022 Terra-Luna collapse]] | -51% | -76% |
| [[2025-26 bear market]] | -45% | -52% |

## What it taught
Volatility on its own isn't a timing signal, but as a sizing tool (inside Twin Trend) it cuts crash damage.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Volatility targeting agent]]

Concepts: [[Volatility]] · [[Position sizing]] · [[Volatility history]] · [[Lesson - Calm markets were better to hold]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Volatility targeting]] · Indicators: [[Standard deviation]] · [[Realized volatility]] · [[Volatility target]]
