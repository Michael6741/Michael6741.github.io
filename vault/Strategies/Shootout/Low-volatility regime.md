---
type: strategy
family: "Volatility"
status: "rejected"
tests_passed: 1
settings: '{"mult": 1.2, "n": 30}'
cagr_2019_2026: 0.358
sharpe_2019_2026: 0.87
max_drawdown: -0.75
luck_p: 0.435
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Low-volatility regime

Method 12 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: Volatility. Settings picked on 2011 to 2018 data: `{"mult": 1.2, "n": 30}`.

**Verdict: rejected, passed 1 of 6 tests.**
- Passed: Crash protection
- Failed: Out of sample, Walk-forward, Nearby settings, Triple costs, Luck test

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 36% · Sharpe 0.87 · worst drop -75%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.65 · triple-cost Sharpe 0.80 · one-day-late return 40%/yr
- Luck test p = 0.44 (lower is better, under 0.10 passes) · in the market 74% of the time · 11.0 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -85% | -91% |
| [[Mt. Gox collapse (2014)]] | -71% | -83% |
| [[2018 crypto winter]] | -62% | -84% |
| [[Covid crash (March 2020)]] | -52% | -52% |
| [[2022 Terra-Luna collapse]] | -72% | -76% |
| [[2025-26 bear market]] | -48% | -52% |

## What it taught
Volatility on its own isn't a timing signal, but as a sizing tool (inside Twin Trend) it cuts crash damage.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[Low-volatility regime agent]]

Concepts: [[Volatility]] · [[Position sizing]] · [[Volatility history]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - Low-volatility regime]] · Indicators: [[Standard deviation]] · [[Realized volatility]]
