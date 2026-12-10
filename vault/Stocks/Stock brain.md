---
type: "index"
updated: "2026-12-10T22:34+00:00"
champion: "S&P 500 buy and hold"
following: "S&P 500 buy and hold"
tags: ['stocks']
---
# Stock brain

The stock side of the bot. Same loop as crypto ([[How the bot learns]]): agents trade on paper, the bot
remembers every result here, and a quarterly review is the only thing that can change what the real
Alpaca paper account holds. Rules: [[How the stock side learns]].

## Right now (2026-12-10 close)
- **Champion:** [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (won the last review: [[Stock review 2026 Q4]])
- **Alpaca paper account follows:** [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (the champion)
- **It should hold:** SPY 100.0%
- **Learning check:** over the last 10 years, switching champions scored a Sharpe of 0.74 vs 0.80 for just holding the S&P 500, so the switching is **not trusted yet**.

## Did learning help? (out of sample, 2011 to now)
| | Per year | [[Sharpe ratio\|Sharpe]] | Worst drop |
|---|---|---|---|
| Learning system (whatever the champion was at the time) | +7.8% | 0.73 | -24% |
| Just holding the S&P 500 | +13.4% | 0.82 | -34% |

Not yet. See [[Testing the learning rule]] and [[Lesson - Stock switching lost to holding the S&P 500]].

## Agents (self-tuned, out of sample since 2011)
| Agent | Family | Per year | Sharpe | Worst drop | Last 12 months | Paper since 2026-12-03 |
|---|---|---|---|---|---|---|
| [[S&P 500 + Bitcoin trend slice (stock agent)\|S&P 500 + Bitcoin trend slice]] | Cross-asset | +29.4% | 1.45 | -36% | +0.2% | $9,590 |
| [[Two of three alarms (stock agent)\|Two of three alarms]] | Simulation-tested | +10.6% | 0.83 | -19% | -0.0% | $9,749 |
| [[Jobs + trend + crash brake (stock agent)\|Jobs + trend + crash brake]] | Simulation-tested | +11.3% | 0.82 | -24% | +0.3% | $9,517 |
| [[S&P 500 buy and hold (stock agent)\|S&P 500 buy and hold]] | Benchmark | +13.4% | 0.82 | -34% | +4.1% | $9,517 |
| [[Jobs + trend (stock agent)\|Jobs + trend]] | Macro | +11.3% | 0.74 | -34% | +2.9% | $9,517 |
| [[Calm Compounder (stock agent)\|Calm Compounder]] | Low volatility | +7.0% | 0.71 | -16% | +11.6% | $9,689 |
| [[Nasdaq trend switch (stock agent)\|Nasdaq trend switch]] | Trend | +10.7% | 0.70 | -32% | +10.0% | $10,008 |
| [[Jobs + trend 1.5x (stock agent)\|Jobs + trend 1.5x]] | Macro | +14.9% | 0.69 | -47% | +1.6% | $9,275 |
| [[S&P 500 trend switch (stock agent)\|S&P 500 trend switch]] | Trend | +8.4% | 0.69 | -27% | -0.5% | $10,008 |
| [[Momentum + calm blend (stock agent)\|Momentum + calm blend]] | Momentum | +7.6% | 0.68 | -23% | +5.7% | $9,670 |
| [[Stock Twin Trend (stock agent)\|Stock Twin Trend]] | Trend | +7.8% | 0.65 | -23% | +12.1% | $10,008 |
| [[All-weather mix (stock agent)\|All-weather mix]] | Diversified | +4.1% | 0.64 | -24% | -1.7% | $10,026 |
| [[Sector rotation (stock agent)\|Sector rotation]] | Rotation | +7.9% | 0.64 | -21% | +21.2% | $9,753 |
| [[Equal-weight S&P 500 (stock agent)\|Equal-weight S&P 500]] | Benchmark | +7.7% | 0.63 | -26% | +7.4% | $9,634 |
| [[Steady momentum (stock agent)\|Steady momentum]] | Momentum | +7.0% | 0.52 | -26% | +0.7% | $9,797 |
| [[Dual momentum (stock agent)\|Dual momentum]] | Rotation | +6.7% | 0.52 | -34% | +6.4% | $10,090 |
| [[Dip buyer (stock agent)\|Dip buyer]] | Mean reversion | +6.1% | 0.37 | -45% | -3.3% | $9,638 |
| [[Momentum leaders (stock agent)\|Momentum leaders]] | Momentum | +5.3% | 0.36 | -38% | -14.5% | $9,626 |

More: [[Stock leaderboard]] · [[Stock reviews]] · [[Stock years]] · [[Testing the learning rule]]

Data: daily prices for 699 stocks and funds since 2005 (every S&P 500 member since 2005 that free
data still has, plus ETFs). Missing delisted stocks flatter stock-picking results a little ([[Survivorship bias]]).

<!-- stockweb -->
## Background
[[Stock market web]] · [[Stock sectors]] · [[Major companies]] · [[US market events]] · [[Stock market cycles]] · [[Markets and the economy]] · [[Stock findings]]
<!-- /stockweb -->
