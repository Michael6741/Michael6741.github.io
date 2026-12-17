---
type: "index"
updated: "2026-12-17T22:34+00:00"
champion: "S&P 500 buy and hold"
following: "S&P 500 buy and hold"
tags: ['stocks']
---
# Stock brain

The stock side of the bot. Same loop as crypto ([[How the bot learns]]): agents trade on paper, the bot
remembers every result here, and a quarterly review is the only thing that can change what the real
Alpaca paper account holds. Rules: [[How the stock side learns]].

## Right now (2026-12-17 close)
- **Champion:** [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (won the last review: [[Stock review 2026 Q4]])
- **Alpaca paper account follows:** [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (the champion)
- **It should hold:** SPY 100.0%
- **Learning check:** over the last 10 years, switching champions scored a Sharpe of 0.76 vs 0.81 for just holding the S&P 500, so the switching is **not trusted yet**.

## Did learning help? (out of sample, 2011 to now)
| | Per year | [[Sharpe ratio\|Sharpe]] | Worst drop |
|---|---|---|---|
| Learning system (whatever the champion was at the time) | +7.9% | 0.74 | -24% |
| Just holding the S&P 500 | +13.5% | 0.83 | -34% |

Not yet. See [[Testing the learning rule]] and [[Lesson - Stock switching lost to holding the S&P 500]].

## Agents (self-tuned, out of sample since 2011)
| Agent | Family | Per year | Sharpe | Worst drop | Last 12 months | Paper since 2026-12-03 |
|---|---|---|---|---|---|---|
| [[S&P 500 + Bitcoin trend slice (stock agent)\|S&P 500 + Bitcoin trend slice]] | Cross-asset | +29.5% | 1.46 | -36% | +2.7% | $9,772 |
| [[Jobs + trend + crash brake (stock agent)\|Jobs + trend + crash brake]] | Simulation-tested | +11.4% | 0.83 | -24% | +3.2% | $9,729 |
| [[Two of three alarms (stock agent)\|Two of three alarms]] | Simulation-tested | +10.6% | 0.83 | -19% | +0.7% | $9,756 |
| [[S&P 500 buy and hold (stock agent)\|S&P 500 buy and hold]] | Benchmark | +13.5% | 0.83 | -34% | +7.1% | $9,729 |
| [[Jobs + trend (stock agent)\|Jobs + trend]] | Macro | +11.4% | 0.74 | -34% | +5.9% | $9,729 |
| [[Nasdaq trend switch (stock agent)\|Nasdaq trend switch]] | Trend | +10.7% | 0.70 | -32% | +12.5% | $10,014 |
| [[Jobs + trend 1.5x (stock agent)\|Jobs + trend 1.5x]] | Macro | +15.1% | 0.70 | -47% | +5.9% | $9,577 |
| [[Calm Compounder (stock agent)\|Calm Compounder]] | Low volatility | +6.8% | 0.69 | -16% | +8.3% | $9,501 |
| [[S&P 500 trend switch (stock agent)\|S&P 500 trend switch]] | Trend | +8.4% | 0.69 | -27% | +0.2% | $10,014 |
| [[Momentum + calm blend (stock agent)\|Momentum + calm blend]] | Momentum | +7.4% | 0.67 | -23% | +3.4% | $9,491 |
| [[Stock Twin Trend (stock agent)\|Stock Twin Trend]] | Trend | +7.8% | 0.65 | -23% | +14.5% | $10,014 |
| [[All-weather mix (stock agent)\|All-weather mix]] | Diversified | +4.1% | 0.64 | -24% | -2.1% | $10,011 |
| [[Equal-weight S&P 500 (stock agent)\|Equal-weight S&P 500]] | Benchmark | +7.7% | 0.63 | -26% | +6.6% | $9,660 |
| [[Sector rotation (stock agent)\|Sector rotation]] | Rotation | +7.7% | 0.63 | -21% | +17.5% | $9,492 |
| [[Steady momentum (stock agent)\|Steady momentum]] | Momentum | +7.0% | 0.52 | -26% | +1.3% | $9,735 |
| [[Dual momentum (stock agent)\|Dual momentum]] | Rotation | +6.7% | 0.52 | -34% | +6.7% | $10,061 |
| [[Dip buyer (stock agent)\|Dip buyer]] | Mean reversion | +6.2% | 0.37 | -45% | -2.3% | $9,761 |
| [[Momentum leaders (stock agent)\|Momentum leaders]] | Momentum | +5.4% | 0.37 | -38% | -11.0% | $9,804 |

More: [[Stock leaderboard]] · [[Stock reviews]] · [[Stock years]] · [[Testing the learning rule]]

Data: daily prices for 699 stocks and funds since 2005 (every S&P 500 member since 2005 that free
data still has, plus ETFs). Missing delisted stocks flatter stock-picking results a little ([[Survivorship bias]]).

<!-- stockweb -->
## Background
[[Stock market web]] · [[Stock sectors]] · [[Major companies]] · [[US market events]] · [[Stock market cycles]] · [[Markets and the economy]] · [[Stock findings]]
<!-- /stockweb -->
