---
type: "stock-agent"
family: "Rotation"
champion: "no"
setting: "lb=126"
paper_value: 10040.96
sharpe_since_2008: 0.4504
updated: "2026-12-07T22:35+00:00"
tags: ['agent', 'stocks', 'rotation']
---
# Dual momentum (stock agent)

**Rule:** US stocks or international stocks, whichever is stronger, or bonds when neither beats T-bills.

## Right now (2026-12-07 close)
- Settings in use: `lb=126` (picked from 3 by [[How the stock side learns|self-tuning]])
- Paper account: $10,040.96 from $10,000 since 2026-12-03 (+0.4%)
- Last 12 months: +5.5%, worst drop -11%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +5.7% | 0.45 | -34% |
| 2011 | +6.7% | 0.52 | -34% |

## Latest review ([[Stock review 2026 Q4]])
Did not pass: Sharpe not high enough, lost most single years, fails with triple costs, fails one day late, other settings weaker.

## How its settings changed
- 2008-01-02: `lb=189` (Sharpe 0.98 on the history before)
- 2008-04-01: `lb=126` (Sharpe 0.90 on the history before)
- 2009-07-01: `lb=189` (Sharpe 0.67 on the history before)
- 2009-10-01: `lb=126` (Sharpe 0.88 on the history before)

## By year
[[Stocks in 2008\|2008]] -1% · [[Stocks in 2009\|2009]] +5% · [[Stocks in 2010\|2010]] -2% · [[Stocks in 2011\|2011]] -1% · [[Stocks in 2012\|2012]] +16% · [[Stocks in 2013\|2013]] +18% · [[Stocks in 2014\|2014]] +11% · [[Stocks in 2015\|2015]] -10% · [[Stocks in 2016\|2016]] +11% · [[Stocks in 2017\|2017]] +18% · [[Stocks in 2018\|2018]] -7% · [[Stocks in 2019\|2019]] +15% · [[Stocks in 2020\|2020]] -8% · [[Stocks in 2021\|2021]] +26% · [[Stocks in 2022\|2022]] -23% · [[Stocks in 2023\|2023]] +15% · [[Stocks in 2024\|2024]] +25% · [[Stocks in 2025\|2025]] +10% · [[Stocks in 2026\|2026]] +6%

[[Stock brain]] · [[Stock leaderboard]]

<!-- stockweb -->
## Background
[[Relative strength]] · [[Absolute momentum]] · [[International stocks]] · [[Treasury bonds]]
<!-- /stockweb -->
