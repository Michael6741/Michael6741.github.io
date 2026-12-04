---
type: "stock-agent"
family: "Benchmark"
champion: "no"
setting: "filt=200"
paper_value: 10000.0
sharpe_since_2008: 0.6467
updated: "2026-12-03T23:32+00:00"
tags: ['agent', 'stocks', 'benchmark']
---
# Equal-weight S&P 500 (stock agent)

**Rule:** Owns every S&P 500 member in equal amounts; optional trend switch.

## Right now (2026-12-03 close)
- Settings in use: `filt=200` (picked from 2 by [[How the stock side learns|self-tuning]])
- Paper account: $10,000.00 from $10,000 since 2026-12-03 (+0.0%)
- Last 12 months: +11.8%, worst drop -8%
- Quarters as champion since 2011: 0

## Out-of-sample record (settings always picked with past data only)
| Since | Per year | Sharpe | Worst drop |
|---|---|---|---|
| 2008 | +8.0% | 0.65 | -26% |
| 2011 | +8.0% | 0.65 | -26% |

## Latest review ([[Stock review 2026 Q4]])
Did not pass: Sharpe not high enough, lost most single years, fails with triple costs, fails one day late, other settings weaker.

## How its settings changed
- 2008-01-02: `filt=0` (Sharpe 0.79 on the history before)
- 2008-04-01: `filt=200` (Sharpe 0.62 on the history before)

## By year
[[Stocks in 2008\|2008]] -7% · [[Stocks in 2009\|2009]] +24% · [[Stocks in 2010\|2010]] +10% · [[Stocks in 2011\|2011]] -4% · [[Stocks in 2012\|2012]] +17% · [[Stocks in 2013\|2013]] +36% · [[Stocks in 2014\|2014]] +15% · [[Stocks in 2015\|2015]] -9% · [[Stocks in 2016\|2016]] +10% · [[Stocks in 2017\|2017]] +21% · [[Stocks in 2018\|2018]] -10% · [[Stocks in 2019\|2019]] +6% · [[Stocks in 2020\|2020]] +18% · [[Stocks in 2021\|2021]] +30% · [[Stocks in 2022\|2022]] -17% · [[Stocks in 2023\|2023]] -3% · [[Stocks in 2024\|2024]] +12% · [[Stocks in 2025\|2025]] +9% · [[Stocks in 2026\|2026]] +10%

[[Stock brain]] · [[Stock leaderboard]]

<!-- stockweb -->
## Background
[[Equal weight vs cap weight]] · [[Market breadth]] · [[Magnificent Seven]] · [[Stock findings - Few stocks drive the market]]
<!-- /stockweb -->
