---
type: "stock-agent"
family: "Simulation-tested"
champion: "no"
setting: "ma=200,u=126,vol=0.25"
paper_value: 9752.48
sharpe_since_2008: 0.8239
updated: "2026-12-11T22:34+00:00"
tags: ['agent', 'stocks', 'simulation-tested']
---
# Two of three alarms (stock agent)

**Rule:** Holds the S&P 500 unless two of three alarms ring: price below its moving average, unemployment rising, volatility above 20-25%. The steadiest rule across simulated economies (smallest drops); trails the market on return. Paper trial only.

## Right now (2026-12-11 close)
- Settings in use: `ma=200,u=126,vol=0.25` (picked from 4 by [[How the stock side learns|self-tuning]])
- Paper account: $9,752.48 from $10,000 since 2026-12-03 (-2.5%)
- Last 12 months: -0.6%, worst drop -11%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +10.2% | 0.82 | -19% |
| 2011 | +10.6% | 0.83 | -19% |

## Latest review ([[Stock review 2026 Q4]])
Not enough out-of-sample history to be judged yet.

## How its settings changed
- 2008-01-02: `ma=200,u=126,vol=0.2` (Sharpe 0.79 on the history before)
- 2008-07-01: `ma=250,u=126,vol=0.2` (Sharpe 0.72 on the history before)
- 2010-07-01: `ma=250,u=126,vol=0.25` (Sharpe 0.58 on the history before)
- 2011-10-03: `ma=200,u=126,vol=0.25` (Sharpe 0.73 on the history before)

## By year
[[Stocks in 2008\|2008]] -1% · [[Stocks in 2009\|2009]] +11% · [[Stocks in 2010\|2010]] +15% · [[Stocks in 2011\|2011]] -10% · [[Stocks in 2012\|2012]] +16% · [[Stocks in 2013\|2013]] +32% · [[Stocks in 2014\|2014]] +13% · [[Stocks in 2015\|2015]] +7% · [[Stocks in 2016\|2016]] +12% · [[Stocks in 2017\|2017]] +22% · [[Stocks in 2018\|2018]] -5% · [[Stocks in 2019\|2019]] +18% · [[Stocks in 2020\|2020]] +9% · [[Stocks in 2021\|2021]] +29% · [[Stocks in 2022\|2022]] -15% · [[Stocks in 2023\|2023]] +18% · [[Stocks in 2024\|2024]] +25% · [[Stocks in 2025\|2025]] +11% · [[Stocks in 2026\|2026]] -0%

[[Stock brain]] · [[Stock leaderboard]]
