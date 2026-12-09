---
type: "index"
updated: "2026-12-09T22:34+00:00"
champion: "S&P 500 buy and hold"
following: "S&P 500 buy and hold"
tags: ['stocks']
---
# Stock brain

The stock side of the bot. Same loop as crypto ([[How the bot learns]]): agents trade on paper, the bot
remembers every result here, and a quarterly review is the only thing that can change what the real
Alpaca paper account holds. Rules: [[How the stock side learns]].

## Right now (2026-12-09 close)
- **Champion:** [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (won the last review: [[Stock review 2026 Q4]])
- **Alpaca paper account follows:** [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (the champion)
- **It should hold:** SPY 100.0%
- **Learning check:** over the last 10 years, switching champions scored a Sharpe of 0.76 vs 0.82 for just holding the S&P 500, so the switching is **not trusted yet**.

## Did learning help? (out of sample, 2011 to now)
| | Per year | [[Sharpe ratio\|Sharpe]] | Worst drop |
|---|---|---|---|
| Learning system (whatever the champion was at the time) | +8.0% | 0.75 | -24% |
| Just holding the S&P 500 | +13.6% | 0.83 | -34% |

Not yet. See [[Testing the learning rule]] and [[Lesson - Stock switching lost to holding the S&P 500]].

## Agents (self-tuned, out of sample since 2011)
| Agent | Family | Per year | Sharpe | Worst drop | Last 12 months | Paper since 2026-12-03 |
|---|---|---|---|---|---|---|
| [[S&P 500 + Bitcoin trend slice (stock agent)\|S&P 500 + Bitcoin trend slice]] | Cross-asset | +29.6% | 1.46 | -36% | +2.7% | $9,835 |
| [[Jobs + trend + crash brake (stock agent)\|Jobs + trend + crash brake]] | Simulation-tested | +11.5% | 0.84 | -24% | +3.2% | $9,805 |
| [[S&P 500 buy and hold (stock agent)\|S&P 500 buy and hold]] | Benchmark | +13.6% | 0.83 | -34% | +7.2% | $9,805 |
| [[Two of three alarms (stock agent)\|Two of three alarms]] | Simulation-tested | +10.6% | 0.83 | -19% | -0.1% | $9,748 |
| [[Jobs + trend (stock agent)\|Jobs + trend]] | Macro | +11.5% | 0.75 | -34% | +5.9% | $9,805 |
| [[Calm Compounder (stock agent)\|Calm Compounder]] | Low volatility | +7.1% | 0.72 | -16% | +13.5% | $9,850 |
| [[Jobs + trend 1.5x (stock agent)\|Jobs + trend 1.5x]] | Macro | +15.3% | 0.70 | -47% | +6.1% | $9,703 |
| [[Nasdaq trend switch (stock agent)\|Nasdaq trend switch]] | Trend | +10.7% | 0.70 | -32% | +10.1% | $10,007 |
| [[Momentum + calm blend (stock agent)\|Momentum + calm blend]] | Momentum | +7.8% | 0.70 | -23% | +7.7% | $9,922 |
| [[S&P 500 trend switch (stock agent)\|S&P 500 trend switch]] | Trend | +8.4% | 0.69 | -27% | -0.6% | $10,007 |
| [[Sector rotation (stock agent)\|Sector rotation]] | Rotation | +8.1% | 0.65 | -21% | +23.7% | $9,989 |
| [[All-weather mix (stock agent)\|All-weather mix]] | Diversified | +4.2% | 0.65 | -24% | -1.1% | $10,090 |
| [[Stock Twin Trend (stock agent)\|Stock Twin Trend]] | Trend | +7.8% | 0.65 | -23% | +12.2% | $10,007 |
| [[Equal-weight S&P 500 (stock agent)\|Equal-weight S&P 500]] | Benchmark | +7.9% | 0.65 | -26% | +10.3% | $9,915 |
| [[Steady momentum (stock agent)\|Steady momentum]] | Momentum | +7.2% | 0.53 | -26% | +3.2% | $10,017 |
| [[Dual momentum (stock agent)\|Dual momentum]] | Rotation | +6.7% | 0.52 | -34% | +6.1% | $10,071 |
| [[Dip buyer (stock agent)\|Dip buyer]] | Mean reversion | +6.3% | 0.37 | -45% | -1.1% | $9,889 |
| [[Momentum leaders (stock agent)\|Momentum leaders]] | Momentum | +5.5% | 0.37 | -38% | -11.8% | $9,906 |

More: [[Stock leaderboard]] · [[Stock reviews]] · [[Stock years]] · [[Testing the learning rule]]

Data: daily prices for 699 stocks and funds since 2005 (every S&P 500 member since 2005 that free
data still has, plus ETFs). Missing delisted stocks flatter stock-picking results a little ([[Survivorship bias]]).

<!-- stockweb -->
## Background
[[Stock market web]] · [[Stock sectors]] · [[Major companies]] · [[US market events]] · [[Stock market cycles]] · [[Markets and the economy]] · [[Stock findings]]
<!-- /stockweb -->
