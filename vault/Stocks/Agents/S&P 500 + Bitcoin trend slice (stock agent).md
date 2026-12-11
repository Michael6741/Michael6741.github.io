---
type: "stock-agent"
family: "Cross-asset"
champion: "no"
setting: "sleeve=0.15,ma=100"
paper_value: 9610.84
sharpe_since_2008: 1.1724
updated: "2026-12-11T22:34+00:00"
tags: ['agent', 'stocks', 'cross-asset']
---
# S&P 500 + Bitcoin trend slice (stock agent)

**Rule:** Holds the S&P 500 with 5-15% in [[Bitcoin]] while Bitcoin is above its moving average (T-bills otherwise). Research only: never the champion, because the stock trader can't buy Bitcoin.

## Right now (2026-12-11 close)
- Settings in use: `sleeve=0.15,ma=100` (picked from 6 by [[How the stock side learns|self-tuning]])
- Paper account: $9,610.84 from $10,000 since 2026-12-03 (-3.9%)
- Last 12 months: -0.1%, worst drop -13%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +24.2% | 1.17 | -46% |
| 2011 | +29.4% | 1.45 | -36% |

## Latest review ([[Stock review 2026 Q4]])
Not enough out-of-sample history to be judged yet.

## How its settings changed
- 2008-01-02: `sleeve=0.15,ma=100` (Sharpe 0.78 on the history before)

## By year
[[Stocks in 2008\|2008]] -32% · [[Stocks in 2009\|2009]] +23% · [[Stocks in 2010\|2010]] +18% · [[Stocks in 2011\|2011]] +109% · [[Stocks in 2012\|2012]] +29% · [[Stocks in 2013\|2013]] +157% · [[Stocks in 2014\|2014]] +6% · [[Stocks in 2015\|2015]] +7% · [[Stocks in 2016\|2016]] +26% · [[Stocks in 2017\|2017]] +87% · [[Stocks in 2018\|2018]] -17% · [[Stocks in 2019\|2019]] +44% · [[Stocks in 2020\|2020]] +30% · [[Stocks in 2021\|2021]] +33% · [[Stocks in 2022\|2022]] -20% · [[Stocks in 2023\|2023]] +32% · [[Stocks in 2024\|2024]] +31% · [[Stocks in 2025\|2025]] +15% · [[Stocks in 2026\|2026]] +0%

[[Stock brain]] · [[Stock leaderboard]]
