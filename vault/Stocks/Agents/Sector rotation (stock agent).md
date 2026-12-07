---
type: "stock-agent"
family: "Rotation"
champion: "no"
setting: "k=4,lb=252"
paper_value: 10022.86
sharpe_since_2008: 0.5069
updated: "2026-12-07T22:35+00:00"
tags: ['agent', 'stocks', 'rotation']
---
# Sector rotation (stock agent)

**Rule:** Holds the 2-4 strongest of 9 sector funds, only those beating T-bills.

## Right now (2026-12-07 close)
- Settings in use: `k=4,lb=252` (picked from 9 by [[How the stock side learns|self-tuning]])
- Paper account: $10,022.86 from $10,000 since 2026-12-03 (+0.2%)
- Last 12 months: +23.6%, worst drop -8%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +6.3% | 0.51 | -24% |
| 2011 | +8.1% | 0.65 | -21% |

## Latest review ([[Stock review 2026 Q4]])
Did not pass: Sharpe not high enough, lost most single years, fails with triple costs, fails one day late, other settings weaker.

## How its settings changed
- 2008-10-01: `k=4,lb=63` (Sharpe 0.28 on the history before)
- 2009-01-02: `k=3,lb=126` (Sharpe 0.26 on the history before)
- 2010-01-04: `k=4,lb=126` (Sharpe 0.50 on the history before)
- 2010-04-01: `k=3,lb=126` (Sharpe 0.56 on the history before)
- 2011-01-03: `k=4,lb=63` (Sharpe 0.38 on the history before)
- 2011-04-01: `k=3,lb=126` (Sharpe 0.46 on the history before)
- 2011-07-01: `k=4,lb=63` (Sharpe 0.45 on the history before)
- 2016-01-04: `k=4,lb=252` (Sharpe 0.55 on the history before)
- 2017-01-03: `k=4,lb=63` (Sharpe 0.53 on the history before)
- 2017-10-02: `k=4,lb=252` (Sharpe 0.57 on the history before)
- 2018-01-02: `k=4,lb=63` (Sharpe 0.60 on the history before)
- 2025-07-01: `k=4,lb=252` (Sharpe 0.57 on the history before)

## By year
[[Stocks in 2008\|2008]] -20% · [[Stocks in 2009\|2009]] +25% · [[Stocks in 2010\|2010]] -6% · [[Stocks in 2011\|2011]] +6% · [[Stocks in 2012\|2012]] +8% · [[Stocks in 2013\|2013]] +30% · [[Stocks in 2014\|2014]] +11% · [[Stocks in 2015\|2015]] -12% · [[Stocks in 2016\|2016]] +3% · [[Stocks in 2017\|2017]] +14% · [[Stocks in 2018\|2018]] -7% · [[Stocks in 2019\|2019]] +17% · [[Stocks in 2020\|2020]] +13% · [[Stocks in 2021\|2021]] +21% · [[Stocks in 2022\|2022]] -11% · [[Stocks in 2023\|2023]] +10% · [[Stocks in 2024\|2024]] +11% · [[Stocks in 2025\|2025]] +2% · [[Stocks in 2026\|2026]] +24%

[[Stock brain]] · [[Stock leaderboard]]

<!-- stockweb -->
## Background
[[Stock sectors]] · [[Relative strength]] · [[Stock findings - Sector leadership]]
<!-- /stockweb -->
