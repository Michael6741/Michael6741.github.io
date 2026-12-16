---
type: "index"
updated: "2026-12-16T22:15+00:00"
champion: "S&P 500 buy and hold"
following: "S&P 500 buy and hold"
tags: ['stocks']
---
# Stock brain

The stock side of the bot. Same loop as crypto ([[How the bot learns]]): agents trade on paper, the bot
remembers every result here, and a quarterly review is the only thing that can change what the real
Alpaca paper account holds. Rules: [[How the stock side learns]].

## Right now (2026-12-16 close)
- **Champion:** [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (won the last review: [[Stock review 2026 Q4]])
- **Alpaca paper account follows:** [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (the champion)
- **It should hold:** SPY 100.0%
- **Learning check:** over the last 10 years, switching champions scored a Sharpe of 0.74 vs 0.80 for just holding the S&P 500, so the switching is **not trusted yet**.

## Did learning help? (out of sample, 2011 to now)
| | Per year | [[Sharpe ratio\|Sharpe]] | Worst drop |
|---|---|---|---|
| Learning system (whatever the champion was at the time) | +7.7% | 0.72 | -24% |
| Just holding the S&P 500 | +13.3% | 0.82 | -34% |

Not yet. See [[Testing the learning rule]] and [[Lesson - Stock switching lost to holding the S&P 500]].

## Agents (self-tuned, out of sample since 2011)
| Agent | Family | Per year | Sharpe | Worst drop | Last 12 months | Paper since 2026-12-03 |
|---|---|---|---|---|---|---|
| [[S&P 500 + Bitcoin trend slice (stock agent)\|S&P 500 + Bitcoin trend slice]] | Cross-asset | +29.3% | 1.45 | -36% | -0.4% | $9,506 |
| [[Two of three alarms (stock agent)\|Two of three alarms]] | Simulation-tested | +10.6% | 0.83 | -19% | +0.4% | $9,756 |
| [[S&P 500 buy and hold (stock agent)\|S&P 500 buy and hold]] | Benchmark | +13.3% | 0.82 | -34% | +3.4% | $9,418 |
| [[Jobs + trend + crash brake (stock agent)\|Jobs + trend + crash brake]] | Simulation-tested | +11.2% | 0.82 | -24% | -0.4% | $9,418 |
| [[Jobs + trend (stock agent)\|Jobs + trend]] | Macro | +11.2% | 0.73 | -34% | +2.2% | $9,418 |
| [[Nasdaq trend switch (stock agent)\|Nasdaq trend switch]] | Trend | +10.7% | 0.70 | -32% | +12.7% | $10,014 |
| [[Calm Compounder (stock agent)\|Calm Compounder]] | Low volatility | +6.7% | 0.69 | -16% | +6.3% | $9,398 |
| [[Jobs + trend 1.5x (stock agent)\|Jobs + trend 1.5x]] | Macro | +14.8% | 0.69 | -47% | +0.5% | $9,125 |
| [[S&P 500 trend switch (stock agent)\|S&P 500 trend switch]] | Trend | +8.4% | 0.69 | -27% | -0.1% | $10,014 |
| [[Momentum + calm blend (stock agent)\|Momentum + calm blend]] | Momentum | +7.4% | 0.67 | -23% | +1.2% | $9,373 |
| [[Stock Twin Trend (stock agent)\|Stock Twin Trend]] | Trend | +7.8% | 0.65 | -23% | +14.4% | $10,014 |
| [[All-weather mix (stock agent)\|All-weather mix]] | Diversified | +4.1% | 0.64 | -24% | -1.8% | $10,018 |
| [[Equal-weight S&P 500 (stock agent)\|Equal-weight S&P 500]] | Benchmark | +7.6% | 0.62 | -26% | +4.0% | $9,484 |
| [[Sector rotation (stock agent)\|Sector rotation]] | Rotation | +7.6% | 0.62 | -21% | +15.5% | $9,380 |
| [[Dual momentum (stock agent)\|Dual momentum]] | Rotation | +6.7% | 0.52 | -34% | +6.8% | $10,101 |
| [[Steady momentum (stock agent)\|Steady momentum]] | Momentum | +6.9% | 0.52 | -26% | -0.3% | $9,639 |
| [[Dip buyer (stock agent)\|Dip buyer]] | Mean reversion | +6.1% | 0.37 | -45% | -5.1% | $9,613 |
| [[Momentum leaders (stock agent)\|Momentum leaders]] | Momentum | +5.3% | 0.36 | -38% | -13.3% | $9,565 |

More: [[Stock leaderboard]] · [[Stock reviews]] · [[Stock years]] · [[Testing the learning rule]]

Data: daily prices for 699 stocks and funds since 2005 (every S&P 500 member since 2005 that free
data still has, plus ETFs). Missing delisted stocks flatter stock-picking results a little ([[Survivorship bias]]).

<!-- stockweb -->
## Background
[[Stock market web]] · [[Stock sectors]] · [[Major companies]] · [[US market events]] · [[Stock market cycles]] · [[Markets and the economy]] · [[Stock findings]]
<!-- /stockweb -->
