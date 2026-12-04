---
type: "stock-agent"
family: "Momentum"
champion: "no"
setting: "n=50,filt=200"
paper_value: 10050.75
sharpe_since_2008: 0.6867
updated: "2026-12-04T22:35+00:00"
tags: ['agent', 'stocks', 'momentum']
---
# Momentum + calm blend (stock agent)

**Rule:** Ranks stocks half on 12-month momentum, half on calmness; buys the best mix.

## Right now (2026-12-04 close)
- Settings in use: `n=50,filt=200` (picked from 4 by [[How the stock side learns|self-tuning]])
- Paper account: $10,050.75 from $10,000 since 2026-12-03 (+0.5%)
- Last 12 months: +7.9%, worst drop -9%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +7.5% | 0.69 | -23% |
| 2011 | +7.9% | 0.71 | -23% |

## Latest review ([[Stock review 2026 Q4]])
Did not pass: Sharpe not high enough, lost most single years, fails with triple costs, fails one day late, other settings weaker.

## How its settings changed
- 2008-01-02: `n=50,filt=0` (Sharpe 0.55 on the history before)
- 2008-04-01: `n=50,filt=200` (Sharpe 0.50 on the history before)

## By year
[[Stocks in 2008\|2008]] -6% · [[Stocks in 2009\|2009]] +18% · [[Stocks in 2010\|2010]] +5% · [[Stocks in 2011\|2011]] +2% · [[Stocks in 2012\|2012]] +12% · [[Stocks in 2013\|2013]] +33% · [[Stocks in 2014\|2014]] +15% · [[Stocks in 2015\|2015]] -3% · [[Stocks in 2016\|2016]] -3% · [[Stocks in 2017\|2017]] +23% · [[Stocks in 2018\|2018]] -4% · [[Stocks in 2019\|2019]] +8% · [[Stocks in 2020\|2020]] +12% · [[Stocks in 2021\|2021]] +20% · [[Stocks in 2022\|2022]] -17% · [[Stocks in 2023\|2023]] -3% · [[Stocks in 2024\|2024]] +23% · [[Stocks in 2025\|2025]] +9% · [[Stocks in 2026\|2026]] +9%

[[Stock brain]] · [[Stock leaderboard]]

<!-- stockweb -->
## Background
[[Low-volatility anomaly]] · [[Momentum crash]] · [[Stock findings - Momentum stocks]] · [[Stock findings - Calm vs wild stocks]]
<!-- /stockweb -->
