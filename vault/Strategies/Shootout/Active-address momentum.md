---
type: strategy
family: "On-chain"
status: "rejected"
tests_passed: 1
settings: '{"fast": 30, "slow": 90}'
cagr_2019_2026: 0.370
sharpe_2019_2026: 0.90
max_drawdown: -0.66
luck_p: 0.183
tested: 2026-12-03
source: "[[Strategy shootout (Dec 2026)]]"
tags: [strategy, shootout]
---
# Active-address momentum

Method 17 of 20 in the [[Strategy shootout (Dec 2026)]]. Family: On-chain. Settings picked on 2011 to 2018 data: `{"fast": 30, "slow": 90}`.

**Verdict: rejected, passed 1 of 6 tests.**
- Passed: Crash protection
- Failed: Out of sample, Walk-forward, Nearby settings, Triple costs, Luck test

## Numbers, 2019 to May 2026 (not used for tuning)
- Yearly return 37% · Sharpe 0.90 · worst drop -66%
- Holding Bitcoin over the same window: 51%/yr, Sharpe 0.98, worst drop -77%
- Walk-forward Sharpe 0.48 · triple-cost Sharpe 0.82 · one-day-late return 33%/yr
- Luck test p = 0.18 (lower is better, under 0.10 passes) · in the market 52% of the time · 13.7 trades a year

## Crashes
| Crash | This method | Holding BTC |
|---|---|---|
| 2011 bubble burst | -53% | -91% |
| 2014-15 Mt. Gox bear | -84% | -83% |
| 2018 bear | -80% | -84% |
| Mar 2020 Covid crash | -52% | -52% |
| 2022 Luna/FTX bear | -57% | -76% |

## What it taught
MVRV was the best on raw return, but the free on-chain data stopped in May 2026, so a live bot can't use it without a paid feed.

Compared with: [[Twin Trend]] (what the bot trades)
