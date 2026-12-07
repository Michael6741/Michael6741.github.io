---
type: "stock-agent"
family: "Momentum"
champion: "no"
setting: "n=10,lb=126,filt=0"
paper_value: 10037.08
sharpe_since_2008: 0.3996
updated: "2026-12-07T22:35+00:00"
tags: ['agent', 'stocks', 'momentum']
---
# Momentum leaders (stock agent)

**Rule:** Buys the S&P 500 stocks that rose most over the last 6 or 12 months (skipping the last month).

## Right now (2026-12-07 close)
- Settings in use: `n=10,lb=126,filt=0` (picked from 12 by [[How the stock side learns|self-tuning]])
- Paper account: $10,037.08 from $10,000 since 2026-12-03 (+0.4%)
- Last 12 months: -10.5%, worst drop -38%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +6.1% | 0.40 | -38% |
| 2011 | +5.6% | 0.38 | -38% |

## Latest review ([[Stock review 2026 Q4]])
Did not pass: Sharpe not high enough, lost most single years, worst drop too big, fails with triple costs, fails one day late, other settings weaker.

## How its settings changed
- 2008-01-02: `n=25,lb=126,filt=200` (Sharpe 0.81 on the history before)
- 2011-04-01: `n=50,lb=126,filt=200` (Sharpe 0.70 on the history before)
- 2012-07-02: `n=25,lb=126,filt=200` (Sharpe 0.49 on the history before)
- 2013-07-01: `n=50,lb=126,filt=200` (Sharpe 0.60 on the history before)
- 2013-10-01: `n=25,lb=126,filt=200` (Sharpe 0.66 on the history before)
- 2014-01-02: `n=50,lb=126,filt=200` (Sharpe 0.72 on the history before)
- 2026-07-01: `n=10,lb=126,filt=0` (Sharpe 0.60 on the history before)

## By year
[[Stocks in 2008\|2008]] +0% · [[Stocks in 2009\|2009]] +27% · [[Stocks in 2010\|2010]] +1% · [[Stocks in 2011\|2011]] -4% · [[Stocks in 2012\|2012]] +6% · [[Stocks in 2013\|2013]] +41% · [[Stocks in 2014\|2014]] +11% · [[Stocks in 2015\|2015]] -6% · [[Stocks in 2016\|2016]] +7% · [[Stocks in 2017\|2017]] +20% · [[Stocks in 2018\|2018]] -4% · [[Stocks in 2019\|2019]] -2% · [[Stocks in 2020\|2020]] +16% · [[Stocks in 2021\|2021]] +28% · [[Stocks in 2022\|2022]] -22% · [[Stocks in 2023\|2023]] -1% · [[Stocks in 2024\|2024]] +17% · [[Stocks in 2025\|2025]] +8% · [[Stocks in 2026\|2026]] -10%

[[Stock brain]] · [[Stock leaderboard]]

<!-- stockweb -->
## Background
[[Factor investing]] · [[Momentum crash]] · [[Relative strength]] · [[Stock findings - Momentum stocks]]
<!-- /stockweb -->
