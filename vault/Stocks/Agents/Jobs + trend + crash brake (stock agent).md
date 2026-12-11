---
type: "stock-agent"
family: "Simulation-tested"
champion: "no"
setting: "ma=200,u=126,drop=0.08,vol=0.3"
paper_value: 9541.51
sharpe_since_2008: 0.8393
updated: "2026-12-11T22:34+00:00"
tags: ['agent', 'stocks', 'simulation-tested']
---
# Jobs + trend + crash brake (stock agent)

**Rule:** Jobs + trend, plus a fast exit when the S&P 500 drops 8-10% in four weeks with volatility above 30%; back in above its 50-day average. Beat buying and holding on risk in 88% of reshuffled histories and 74% of made-up economies, then beat both the market and Jobs + trend on risk in real 1990-2026 data it never saw. Paper trial only.

## Right now (2026-12-11 close)
- Settings in use: `ma=200,u=126,drop=0.08,vol=0.3` (picked from 8 by [[How the stock side learns|self-tuning]])
- Paper account: $9,541.51 from $10,000 since 2026-12-03 (-4.6%)
- Last 12 months: -0.1%, worst drop -11%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +11.2% | 0.84 | -24% |
| 2011 | +11.3% | 0.82 | -24% |

## Latest review ([[Stock review 2026 Q4]])
Not enough out-of-sample history to be judged yet.

## How its settings changed
- 2008-01-02: `ma=250,u=252,drop=0.08,vol=0.3` (Sharpe 0.57 on the history before)
- 2011-10-03: `ma=250,u=126,drop=0.08,vol=0.3` (Sharpe 0.62 on the history before)
- 2025-07-01: `ma=200,u=126,drop=0.08,vol=0.3` (Sharpe 0.84 on the history before)

## By year
[[Stocks in 2008\|2008]] +1% · [[Stocks in 2009\|2009]] +18% · [[Stocks in 2010\|2010]] +14% · [[Stocks in 2011\|2011]] -1% · [[Stocks in 2012\|2012]] +16% · [[Stocks in 2013\|2013]] +32% · [[Stocks in 2014\|2014]] +13% · [[Stocks in 2015\|2015]] +1% · [[Stocks in 2016\|2016]] +12% · [[Stocks in 2017\|2017]] +22% · [[Stocks in 2018\|2018]] -5% · [[Stocks in 2019\|2019]] +25% · [[Stocks in 2020\|2020]] +15% · [[Stocks in 2021\|2021]] +29% · [[Stocks in 2022\|2022]] -14% · [[Stocks in 2023\|2023]] +18% · [[Stocks in 2024\|2024]] +25% · [[Stocks in 2025\|2025]] +3% · [[Stocks in 2026\|2026]] +0%

[[Stock brain]] · [[Stock leaderboard]]
