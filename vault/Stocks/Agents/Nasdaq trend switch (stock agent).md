---
type: "stock-agent"
family: "Trend"
champion: "no"
setting: "ma=100"
paper_value: 10003.28
sharpe_since_2008: 0.6727
updated: "2026-12-04T22:35+00:00"
tags: ['agent', 'stocks', 'trend']
---
# Nasdaq trend switch (stock agent)

**Rule:** Holds the Nasdaq 100 (QQQ) while it is above its moving average, T-bills when below.

## Right now (2026-12-04 close)
- Settings in use: `ma=100` (picked from 2 by [[How the stock side learns|self-tuning]])
- Paper account: $10,003.28 from $10,000 since 2026-12-03 (+0.0%)
- Last 12 months: +10.2%, worst drop -11%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +10.0% | 0.67 | -32% |
| 2011 | +10.7% | 0.70 | -32% |

## Latest review ([[Stock review 2026 Q4]])
Did not pass: Sharpe not high enough, lost most single years, fails with triple costs.

## How its settings changed
- 2008-01-02: `ma=200` (Sharpe 0.81 on the history before)
- 2020-04-01: `ma=100` (Sharpe 0.60 on the history before)
- 2024-10-01: `ma=200` (Sharpe 0.76 on the history before)
- 2026-04-01: `ma=100` (Sharpe 0.75 on the history before)

## By year
[[Stocks in 2008\|2008]] -13% · [[Stocks in 2009\|2009]] +29% · [[Stocks in 2010\|2010]] +8% · [[Stocks in 2011\|2011]] -26% · [[Stocks in 2012\|2012]] +11% · [[Stocks in 2013\|2013]] +33% · [[Stocks in 2014\|2014]] +19% · [[Stocks in 2015\|2015]] +0% · [[Stocks in 2016\|2016]] -1% · [[Stocks in 2017\|2017]] +33% · [[Stocks in 2018\|2018]] +6% · [[Stocks in 2019\|2019]] +22% · [[Stocks in 2020\|2020]] +10% · [[Stocks in 2021\|2021]] +27% · [[Stocks in 2022\|2022]] -14% · [[Stocks in 2023\|2023]] +44% · [[Stocks in 2024\|2024]] +5% · [[Stocks in 2025\|2025]] +10% · [[Stocks in 2026\|2026]] +12%

[[Stock brain]] · [[Stock leaderboard]]

<!-- stockweb -->
## Background
[[Nasdaq-100]] · [[Technology]] · [[Absolute momentum]] · [[Stock findings - Above and below the 200-day average]]
<!-- /stockweb -->
