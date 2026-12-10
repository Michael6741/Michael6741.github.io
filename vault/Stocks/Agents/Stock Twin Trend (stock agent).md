---
type: "stock-agent"
family: "Trend"
champion: "no"
setting: "ma=100,vt=0.18"
paper_value: 10007.64
sharpe_since_2008: 0.618
updated: "2026-12-10T22:34+00:00"
tags: ['agent', 'stocks', 'trend']
---
# Stock Twin Trend (stock agent)

**Rule:** The crypto bot's Twin Trend rule moved to stocks: S&P 500 + Nasdaq 100, trend filter, volatility target, 75/25 tilt.

## Right now (2026-12-10 close)
- Settings in use: `ma=100,vt=0.18` (picked from 6 by [[How the stock side learns|self-tuning]])
- Paper account: $10,007.64 from $10,000 since 2026-12-03 (+0.1%)
- Last 12 months: +12.1%, worst drop -7%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +7.1% | 0.62 | -23% |
| 2011 | +7.8% | 0.65 | -23% |

## Latest review ([[Stock review 2026 Q4]])
Did not pass: Sharpe not high enough, lost most single years, fails with triple costs, other settings weaker.

## How its settings changed
- 2008-01-02: `ma=200,vt=0.12` (Sharpe 0.53 on the history before)
- 2011-07-01: `ma=200,vt=0.18` (Sharpe 0.46 on the history before)
- 2011-10-03: `ma=200,vt=0.12` (Sharpe 0.25 on the history before)
- 2012-07-02: `ma=200,vt=0.18` (Sharpe 0.26 on the history before)
- 2014-01-02: `ma=200,vt=0.12` (Sharpe 0.52 on the history before)
- 2015-07-01: `ma=200,vt=0.18` (Sharpe 0.55 on the history before)
- 2018-01-02: `ma=200,vt=0.12` (Sharpe 0.56 on the history before)
- 2018-07-02: `ma=200,vt=0.18` (Sharpe 0.56 on the history before)
- 2018-10-01: `ma=200,vt=0.12` (Sharpe 0.59 on the history before)
- 2019-07-01: `ma=200,vt=0.18` (Sharpe 0.47 on the history before)
- 2020-04-01: `ma=100,vt=0.18` (Sharpe 0.49 on the history before)

## By year
[[Stocks in 2008\|2008]] -5% · [[Stocks in 2009\|2009]] +13% · [[Stocks in 2010\|2010]] +3% · [[Stocks in 2011\|2011]] -17% · [[Stocks in 2012\|2012]] +8% · [[Stocks in 2013\|2013]] +33% · [[Stocks in 2014\|2014]] +13% · [[Stocks in 2015\|2015]] -10% · [[Stocks in 2016\|2016]] +4% · [[Stocks in 2017\|2017]] +22% · [[Stocks in 2018\|2018]] -5% · [[Stocks in 2019\|2019]] +12% · [[Stocks in 2020\|2020]] -2% · [[Stocks in 2021\|2021]] +27% · [[Stocks in 2022\|2022]] -15% · [[Stocks in 2023\|2023]] +34% · [[Stocks in 2024\|2024]] +17% · [[Stocks in 2025\|2025]] +7% · [[Stocks in 2026\|2026]] +14%

[[Stock brain]] · [[Stock leaderboard]]

<!-- stockweb -->
## Background
[[Nasdaq-100]] · [[Volatility sizing]] · [[Absolute momentum]] · [[Stock findings - Above and below the 200-day average]]
<!-- /stockweb -->
