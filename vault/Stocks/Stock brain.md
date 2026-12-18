---
type: "index"
updated: "2026-12-18T22:33+00:00"
champion: "S&P 500 buy and hold"
following: "S&P 500 buy and hold"
tags: ['stocks']
---
# Stock brain

The stock side of the bot. Same loop as crypto ([[How the bot learns]]): agents trade on paper, the bot
remembers every result here, and a quarterly review is the only thing that can change what the real
Alpaca paper account holds. Rules: [[How the stock side learns]].

## Right now (2026-12-18 close)
- **Champion:** [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (won the last review: [[Stock review 2026 Q4]])
- **Alpaca paper account follows:** [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (the champion)
- **It should hold:** SPY 100.0%
- **Learning check:** over the last 10 years, switching champions scored a Sharpe of 0.77 vs 0.82 for just holding the S&P 500, so the switching is **not trusted yet**.

## Did learning help? (out of sample, 2011 to now)
| | Per year | [[Sharpe ratio\|Sharpe]] | Worst drop |
|---|---|---|---|
| Learning system (whatever the champion was at the time) | +8.0% | 0.74 | -24% |
| Just holding the S&P 500 | +13.6% | 0.83 | -34% |

Not yet. See [[Testing the learning rule]] and [[Lesson - Stock switching lost to holding the S&P 500]].

## Agents (self-tuned, out of sample since 2011)
| Agent | Family | Per year | Sharpe | Worst drop | Last 12 months | Paper since 2026-12-03 |
|---|---|---|---|---|---|---|
| [[S&P 500 + Bitcoin trend slice (stock agent)\|S&P 500 + Bitcoin trend slice]] | Cross-asset | +29.6% | 1.46 | -36% | +4.7% | $9,869 |
| [[Jobs + trend + crash brake (stock agent)\|Jobs + trend + crash brake]] | Simulation-tested | +11.5% | 0.83 | -24% | +5.5% | $9,840 |
| [[S&P 500 buy and hold (stock agent)\|S&P 500 buy and hold]] | Benchmark | +13.6% | 0.83 | -34% | +9.5% | $9,840 |
| [[Two of three alarms (stock agent)\|Two of three alarms]] | Simulation-tested | +10.6% | 0.83 | -19% | +1.8% | $9,759 |
| [[Jobs + trend (stock agent)\|Jobs + trend]] | Macro | +11.5% | 0.75 | -34% | +8.3% | $9,840 |
| [[Jobs + trend 1.5x (stock agent)\|Jobs + trend 1.5x]] | Macro | +15.3% | 0.70 | -47% | +9.5% | $9,741 |
| [[Nasdaq trend switch (stock agent)\|Nasdaq trend switch]] | Trend | +10.7% | 0.70 | -32% | +14.6% | $10,017 |
| [[Calm Compounder (stock agent)\|Calm Compounder]] | Low volatility | +6.8% | 0.70 | -16% | +7.7% | $9,531 |
| [[S&P 500 trend switch (stock agent)\|S&P 500 trend switch]] | Trend | +8.4% | 0.69 | -27% | +1.4% | $10,017 |
| [[Momentum + calm blend (stock agent)\|Momentum + calm blend]] | Momentum | +7.5% | 0.68 | -23% | +4.0% | $9,571 |
| [[Stock Twin Trend (stock agent)\|Stock Twin Trend]] | Trend | +7.8% | 0.65 | -23% | +16.1% | $10,017 |
| [[All-weather mix (stock agent)\|All-weather mix]] | Diversified | +4.1% | 0.64 | -24% | -2.1% | $9,990 |
| [[Equal-weight S&P 500 (stock agent)\|Equal-weight S&P 500]] | Benchmark | +7.8% | 0.64 | -26% | +8.0% | $9,765 |
| [[Sector rotation (stock agent)\|Sector rotation]] | Rotation | +7.8% | 0.63 | -21% | +20.3% | $9,603 |
| [[Steady momentum (stock agent)\|Steady momentum]] | Momentum | +7.0% | 0.52 | -26% | +4.0% | $9,815 |
| [[Dual momentum (stock agent)\|Dual momentum]] | Rotation | +6.7% | 0.52 | -34% | +7.6% | $10,033 |
| [[Dip buyer (stock agent)\|Dip buyer]] | Mean reversion | +6.2% | 0.37 | -45% | +0.0% | $9,868 |
| [[Momentum leaders (stock agent)\|Momentum leaders]] | Momentum | +5.5% | 0.37 | -38% | -8.1% | $9,919 |

More: [[Stock leaderboard]] · [[Stock reviews]] · [[Stock years]] · [[Testing the learning rule]]

Data: daily prices for 699 stocks and funds since 2005 (every S&P 500 member since 2005 that free
data still has, plus ETFs). Missing delisted stocks flatter stock-picking results a little ([[Survivorship bias]]).

<!-- stockweb -->
## Background
[[Stock market web]] · [[Stock sectors]] · [[Major companies]] · [[US market events]] · [[Stock market cycles]] · [[Markets and the economy]] · [[Stock findings]]
<!-- /stockweb -->
