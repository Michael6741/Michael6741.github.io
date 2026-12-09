---
type: "stock-agent"
family: "Low volatility"
champion: "no"
setting: "n=25,vw=126,filt=200"
paper_value: 9850.25
sharpe_since_2008: 0.7021
updated: "2026-12-09T22:34+00:00"
tags: ['agent', 'stocks', 'low-volatility']
---
# Calm Compounder (stock agent)

**Rule:** Buys the calmest S&P 500 stocks (lowest volatility) each month; optional S&P trend switch to T-bills.

## Right now (2026-12-09 close)
- Settings in use: `n=25,vw=126,filt=200` (picked from 12 by [[How the stock side learns|self-tuning]])
- Paper account: $9,850.25 from $10,000 since 2026-12-03 (-1.5%)
- Last 12 months: +13.5%, worst drop -12%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +6.7% | 0.70 | -16% |
| 2011 | +7.1% | 0.72 | -16% |

## Latest review ([[Stock review 2026 Q4]])
Did not pass: Sharpe not high enough, lost most single years, fails with triple costs, fails one day late, other settings weaker.

## How its settings changed
- 2008-01-02: `n=25,vw=126,filt=0` (Sharpe 0.83 on the history before)
- 2008-04-01: `n=25,vw=126,filt=200` (Sharpe 0.78 on the history before)
- 2018-10-01: `n=100,vw=126,filt=200` (Sharpe 0.94 on the history before)
- 2019-10-01: `n=25,vw=126,filt=200` (Sharpe 0.87 on the history before)
- 2020-01-02: `n=100,vw=126,filt=200` (Sharpe 0.85 on the history before)
- 2020-04-01: `n=25,vw=126,filt=200` (Sharpe 0.82 on the history before)
- 2020-10-01: `n=25,vw=252,filt=200` (Sharpe 0.85 on the history before)
- 2021-04-01: `n=100,vw=126,filt=200` (Sharpe 0.86 on the history before)
- 2022-04-01: `n=25,vw=126,filt=200` (Sharpe 0.86 on the history before)
- 2022-07-01: `n=25,vw=252,filt=200` (Sharpe 0.84 on the history before)
- 2023-04-03: `n=25,vw=126,filt=200` (Sharpe 0.82 on the history before)

## By year
[[Stocks in 2008\|2008]] -7% · [[Stocks in 2009\|2009]] +21% · [[Stocks in 2010\|2010]] +2% · [[Stocks in 2011\|2011]] +7% · [[Stocks in 2012\|2012]] +8% · [[Stocks in 2013\|2013]] +23% · [[Stocks in 2014\|2014]] +14% · [[Stocks in 2015\|2015]] -3% · [[Stocks in 2016\|2016]] +8% · [[Stocks in 2017\|2017]] +12% · [[Stocks in 2018\|2018]] -9% · [[Stocks in 2019\|2019]] +7% · [[Stocks in 2020\|2020]] +10% · [[Stocks in 2021\|2021]] +21% · [[Stocks in 2022\|2022]] -11% · [[Stocks in 2023\|2023]] -1% · [[Stocks in 2024\|2024]] +12% · [[Stocks in 2025\|2025]] +8% · [[Stocks in 2026\|2026]] +12%

[[Stock brain]] · [[Stock leaderboard]]

<!-- stockweb -->
## Background
[[Low-volatility anomaly]] · [[Defensive sectors]] · [[Factor investing]] · [[Stock findings - Calm vs wild stocks]]
<!-- /stockweb -->
