---
type: "stock-agent"
family: "Trend"
champion: "no"
setting: "ma=150,freq=M"
paper_value: 10007.64
sharpe_since_2008: 0.6652
updated: "2026-12-10T22:34+00:00"
tags: ['agent', 'stocks', 'trend']
---
# S&P 500 trend switch (stock agent)

**Rule:** Holds the S&P 500 while it is above its moving average, T-bills when below.

## Right now (2026-12-10 close)
- Settings in use: `ma=150,freq=M` (picked from 8 by [[How the stock side learns|self-tuning]])
- Paper account: $10,007.64 from $10,000 since 2026-12-03 (+0.1%)
- Last 12 months: -0.5%, worst drop -11%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +7.9% | 0.67 | -27% |
| 2011 | +8.4% | 0.69 | -27% |

## Latest review ([[Stock review 2026 Q4]])
Did not pass: Sharpe not high enough, lost most single years, fails with triple costs, fails one day late.

## How its settings changed
- 2008-01-02: `ma=200,freq=M` (Sharpe 0.78 on the history before)
- 2008-04-01: `ma=150,freq=M` (Sharpe 0.75 on the history before)
- 2008-07-01: `ma=200,freq=M` (Sharpe 0.72 on the history before)
- 2011-10-03: `ma=150,freq=M` (Sharpe 0.72 on the history before)
- 2016-04-01: `ma=200,freq=M` (Sharpe 0.72 on the history before)
- 2019-01-02: `ma=150,freq=M` (Sharpe 0.79 on the history before)

## By year
[[Stocks in 2008\|2008]] -7% · [[Stocks in 2009\|2009]] +20% · [[Stocks in 2010\|2010]] +7% · [[Stocks in 2011\|2011]] -2% · [[Stocks in 2012\|2012]] +8% · [[Stocks in 2013\|2013]] +32% · [[Stocks in 2014\|2014]] +13% · [[Stocks in 2015\|2015]] -10% · [[Stocks in 2016\|2016]] +4% · [[Stocks in 2017\|2017]] +22% · [[Stocks in 2018\|2018]] -7% · [[Stocks in 2019\|2019]] +17% · [[Stocks in 2020\|2020]] +19% · [[Stocks in 2021\|2021]] +29% · [[Stocks in 2022\|2022]] -21% · [[Stocks in 2023\|2023]] +8% · [[Stocks in 2024\|2024]] +25% · [[Stocks in 2025\|2025]] +12% · [[Stocks in 2026\|2026]] -1%

[[Stock brain]] · [[Stock leaderboard]]

<!-- stockweb -->
## Background
[[S&P 500]] · [[Absolute momentum]] · [[Stock findings - Above and below the 200-day average]] · [[Stock market cycles]]
<!-- /stockweb -->
