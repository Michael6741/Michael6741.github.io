---
type: "stock-agent"
family: "Mean reversion"
champion: "no"
setting: "n=10,lb=10"
paper_value: 10000.0
sharpe_since_2008: 0.1687
updated: "2026-12-03T23:32+00:00"
tags: ['agent', 'stocks', 'mean-reversion']
---
# Dip buyer (stock agent)

**Rule:** Each week buys S&P 500 stocks in an uptrend that fell the most over the last 1-2 weeks.

## Right now (2026-12-03 close)
- Settings in use: `n=10,lb=10` (picked from 4 by [[How the stock side learns|self-tuning]])
- Paper account: $10,000.00 from $10,000 since 2026-12-03 (+0.0%)
- Last 12 months: +2.8%, worst drop -31%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +1.0% | 0.17 | -65% |
| 2011 | +6.3% | 0.38 | -45% |

## Latest review ([[Stock review 2026 Q4]])
Did not pass: Sharpe not high enough, lost most single years, worst drop too big, fails with triple costs, fails one day late, other settings weaker.

## How its settings changed
- 2008-01-02: `n=20,lb=5` (Sharpe 0.63 on the history before)
- 2008-07-01: `n=10,lb=10` (Sharpe 0.24 on the history before)
- 2008-10-01: `n=10,lb=5` (Sharpe -0.06 on the history before)
- 2010-07-01: `n=20,lb=5` (Sharpe -0.26 on the history before)
- 2011-01-03: `n=10,lb=10` (Sharpe -0.11 on the history before)

## By year
[[Stocks in 2008\|2008]] -53% · [[Stocks in 2009\|2009]] +1% · [[Stocks in 2010\|2010]] -3% · [[Stocks in 2011\|2011]] +2% · [[Stocks in 2012\|2012]] +3% · [[Stocks in 2013\|2013]] +47% · [[Stocks in 2014\|2014]] -6% · [[Stocks in 2015\|2015]] -3% · [[Stocks in 2016\|2016]] +25% · [[Stocks in 2017\|2017]] +35% · [[Stocks in 2018\|2018]] -5% · [[Stocks in 2019\|2019]] +15% · [[Stocks in 2020\|2020]] +10% · [[Stocks in 2021\|2021]] +25% · [[Stocks in 2022\|2022]] -20% · [[Stocks in 2023\|2023]] -2% · [[Stocks in 2024\|2024]] +2% · [[Stocks in 2025\|2025]] -9% · [[Stocks in 2026\|2026]] +1%

[[Stock brain]] · [[Stock leaderboard]]

<!-- stockweb -->
## Background
[[Capitulation]] · [[Mean reversion]] · [[Stock findings - After big down days]]
<!-- /stockweb -->
