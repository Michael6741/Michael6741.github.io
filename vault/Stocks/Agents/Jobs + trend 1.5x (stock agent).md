---
type: "stock-agent"
family: "Macro"
champion: "no"
setting: "ma=150,u=126,lev=1.5"
paper_value: 8977.95
sharpe_since_2008: 0.6601
updated: "2026-12-15T22:34+00:00"
tags: ['agent', 'stocks', 'macro']
---
# Jobs + trend 1.5x (stock agent)

**Rule:** Jobs + trend, scaled to the market's own swings with a 2x S&P 500 fund (half SPY, half SSO when in). The only stock rule that beat the S&P 500 on return AND risk in the 1990-2026 test.

## Right now (2026-12-15 close)
- Settings in use: `ma=150,u=126,lev=1.5` (picked from 9 by [[How the stock side learns|self-tuning]])
- Paper account: $8,977.95 from $10,000 since 2026-12-03 (-10.2%)
- Last 12 months: -1.4%, worst drop -15%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +13.6% | 0.66 | -47% |
| 2011 | +14.7% | 0.68 | -47% |

## Latest review ([[Stock review 2026 Q4]])
Did not pass: Sharpe not high enough, lost most single years, worst drop too big, fails with triple costs, fails one day late, other settings weaker.

## How its settings changed
- 2008-01-02: `ma=250,u=126,lev=1.5` (Sharpe 0.74 on the history before)
- 2008-04-01: `ma=200,u=126,lev=1.5` (Sharpe 0.68 on the history before)
- 2008-07-01: `ma=250,u=126,lev=1.5` (Sharpe 0.60 on the history before)
- 2010-07-01: `ma=150,u=365,lev=1.5` (Sharpe 0.56 on the history before)
- 2011-10-03: `ma=150,u=126,lev=1.5` (Sharpe 0.59 on the history before)
- 2019-04-01: `ma=150,u=365,lev=1.5` (Sharpe 0.82 on the history before)
- 2020-04-01: `ma=150,u=126,lev=1.5` (Sharpe 0.82 on the history before)

## By year
[[Stocks in 2008\|2008]] -9% · [[Stocks in 2009\|2009]] +28% · [[Stocks in 2010\|2010]] +8% · [[Stocks in 2011\|2011]] +0% · [[Stocks in 2012\|2012]] +24% · [[Stocks in 2013\|2013]] +51% · [[Stocks in 2014\|2014]] +20% · [[Stocks in 2015\|2015]] +1% · [[Stocks in 2016\|2016]] +14% · [[Stocks in 2017\|2017]] +33% · [[Stocks in 2018\|2018]] -9% · [[Stocks in 2019\|2019]] +31% · [[Stocks in 2020\|2020]] +8% · [[Stocks in 2021\|2021]] +44% · [[Stocks in 2022\|2022]] -29% · [[Stocks in 2023\|2023]] +27% · [[Stocks in 2024\|2024]] +35% · [[Stocks in 2025\|2025]] +16% · [[Stocks in 2026\|2026]] -2%

[[Stock brain]] · [[Stock leaderboard]]
