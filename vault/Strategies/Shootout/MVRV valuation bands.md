---
type: strategy
family: "On-chain"
status: "candidate"
tests_passed: 5
settings: '{"hi": 3.5, "lo": 1.0}'
cagr_2019_2026: 0.611
sharpe_2019_2026: 1.18
max_drawdown: -0.61
luck_p: 0.106
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# MVRV valuation bands

Method 16 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: On-chain. Settings picked on 2011 to 2018 data: `{"hi": 3.5, "lo": 1.0}`.

**Verdict: candidate, passed 5 of 6 tests.**
- Passed: Out of sample, Walk-forward, Nearby settings, Triple costs, Crash protection
- Failed: Luck test

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 61% · Sharpe 1.18 · worst drop -61%
- Holding [[Bitcoin]] over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 1.18 · triple-cost Sharpe 1.18 · one-day-late return 63%/yr
- Luck test p = 0.11 (lower is better, under 0.10 passes) · in the market 81% of the time · 0.3 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| [[2011 bubble burst]] | -58% | -91% |
| [[Mt. Gox collapse (2014)]] | -47% | -83% |
| [[2018 crypto winter]] | -34% | -84% |
| [[Covid crash (March 2020)]] | -52% | -52% |
| [[2022 Terra-Luna collapse]] | -29% | -76% |

## What it taught
MVRV was the best on raw return, but the free on-chain data stopped in May 2026, so a live bot can't use it without a paid feed.

Compared with: [[Twin Trend]] (what the bot trades) · Agent: [[MVRV valuation bands agent]]

Concepts: [[On-chain data]] · [[Paid on-chain data for MVRV]] · [[Market sentiment]]
Tests: [[Out-of-sample test]] · [[Walk-forward test]] · [[Parameter sensitivity]] · [[Stress test]] · [[Luck test]] · [[Drawdown]] · [[Monte Carlo test]] · [[Sharpe ratio]] · [[Yearly return (CAGR)]]

<!-- web -->
Database: [[Findings - MVRV valuation bands]] · Indicators: [[MVRV ratio]]
