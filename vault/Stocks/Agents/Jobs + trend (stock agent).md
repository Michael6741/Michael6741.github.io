---
type: "stock-agent"
family: "Macro"
champion: "no"
setting: "ma=150,u=126,lev=1.0"
paper_value: 9541.51
sharpe_since_2008: 0.7104
updated: "2026-12-11T22:34+00:00"
tags: ['agent', 'stocks', 'macro']
---
# Jobs + trend (stock agent)

**Rule:** Holds the S&P 500, stepping into T-bills only when its price is below its moving average AND unemployment is rising. Found in the Dec 2026 'beat the S&P 500' study (1990-2026 test).

## Right now (2026-12-11 close)
- Settings in use: `ma=150,u=126,lev=1.0` (picked from 9 by [[How the stock side learns|self-tuning]])
- Paper account: $9,541.51 from $10,000 since 2026-12-03 (-4.6%)
- Last 12 months: +2.5%, worst drop -10%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +10.4% | 0.71 | -34% |
| 2011 | +11.3% | 0.74 | -34% |

## Latest review ([[Stock review 2026 Q4]])
Did not pass: Sharpe not high enough, lost most single years, fails with triple costs, fails one day late, other settings weaker.

## How its settings changed
- 2008-01-02: `ma=250,u=126,lev=1.0` (Sharpe 0.78 on the history before)
- 2008-04-01: `ma=200,u=126,lev=1.0` (Sharpe 0.72 on the history before)
- 2008-07-01: `ma=250,u=126,lev=1.0` (Sharpe 0.65 on the history before)
- 2010-07-01: `ma=150,u=365,lev=1.0` (Sharpe 0.60 on the history before)
- 2010-10-01: `ma=200,u=126,lev=1.0` (Sharpe 0.66 on the history before)
- 2011-01-03: `ma=150,u=365,lev=1.0` (Sharpe 0.78 on the history before)
- 2011-10-03: `ma=150,u=126,lev=1.0` (Sharpe 0.61 on the history before)
- 2019-04-01: `ma=150,u=365,lev=1.0` (Sharpe 0.85 on the history before)
- 2020-04-01: `ma=150,u=126,lev=1.0` (Sharpe 0.85 on the history before)

## By year
[[Stocks in 2008\|2008]] -5% · [[Stocks in 2009\|2009]] +18% · [[Stocks in 2010\|2010]] +6% · [[Stocks in 2011\|2011]] +2% · [[Stocks in 2012\|2012]] +16% · [[Stocks in 2013\|2013]] +32% · [[Stocks in 2014\|2014]] +13% · [[Stocks in 2015\|2015]] +1% · [[Stocks in 2016\|2016]] +10% · [[Stocks in 2017\|2017]] +22% · [[Stocks in 2018\|2018]] -5% · [[Stocks in 2019\|2019]] +21% · [[Stocks in 2020\|2020]] +9% · [[Stocks in 2021\|2021]] +29% · [[Stocks in 2022\|2022]] -19% · [[Stocks in 2023\|2023]] +20% · [[Stocks in 2024\|2024]] +25% · [[Stocks in 2025\|2025]] +12% · [[Stocks in 2026\|2026]] +3%

[[Stock brain]] · [[Stock leaderboard]]
