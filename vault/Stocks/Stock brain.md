---
type: "index"
updated: "2026-12-03T23:32+00:00"
champion: "S&P 500 buy and hold"
following: "S&P 500 buy and hold"
tags: ['stocks']
---
# Stock brain

The stock side of the bot. Same loop as crypto ([[How the bot learns]]): agents trade on paper, the bot
remembers every result here, and a quarterly review is the only thing that can change what the real
Alpaca paper account holds. Rules: [[How the stock side learns]].

## Right now (2026-12-03 close)
- **Champion:** [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (won the last review: [[Stock review 2026 Q4]])
- **Alpaca paper account follows:** [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (the champion)
- **It should hold:** SPY 100.0%
- **Learning check:** over the last 10 years, switching champions scored a Sharpe of 0.78 vs 0.85 for just holding the S&P 500, so the switching is **not trusted yet**.

## Did learning help? (out of sample, 2011 to now)
| | Per year | [[Sharpe ratio\|Sharpe]] | Worst drop |
|---|---|---|---|
| Learning system (whatever the champion was at the time) | +8.1% | 0.76 | -24% |
| Just holding the S&P 500 | +13.8% | 0.84 | -34% |

Not yet. See [[Testing the learning rule]] and [[Lesson - Stock switching lost to holding the S&P 500]].

## Agents (self-tuned, out of sample since 2011)
| Agent | Family | Per year | Sharpe | Worst drop | Last 12 months | Paper since 2026-12-03 |
|---|---|---|---|---|---|---|
| [[S&P 500 buy and hold (stock agent)\|S&P 500 buy and hold]] | Benchmark | +13.8% | 0.84 | -34% | +9.6% | $10,000 |
| [[Calm Compounder (stock agent)\|Calm Compounder]] | Low volatility | +7.2% | 0.73 | -16% | +12.8% | $10,000 |
| [[Nasdaq trend switch (stock agent)\|Nasdaq trend switch]] | Trend | +10.7% | 0.70 | -32% | +10.5% | $10,000 |
| [[Momentum + calm blend (stock agent)\|Momentum + calm blend]] | Momentum | +7.7% | 0.70 | -23% | +7.0% | $10,000 |
| [[S&P 500 trend switch (stock agent)\|S&P 500 trend switch]] | Trend | +8.4% | 0.69 | -27% | -0.3% | $10,000 |
| [[Sector rotation (stock agent)\|Sector rotation]] | Rotation | +8.1% | 0.65 | -21% | +23.4% | $10,000 |
| [[Equal-weight S&P 500 (stock agent)\|Equal-weight S&P 500]] | Benchmark | +8.0% | 0.65 | -26% | +11.8% | $10,000 |
| [[Stock Twin Trend (stock agent)\|Stock Twin Trend]] | Trend | +7.8% | 0.65 | -23% | +12.3% | $10,000 |
| [[All-weather mix (stock agent)\|All-weather mix]] | Diversified | +4.1% | 0.64 | -24% | -2.4% | $10,000 |
| [[Steady momentum (stock agent)\|Steady momentum]] | Momentum | +7.2% | 0.53 | -26% | +4.7% | $10,000 |
| [[Dual momentum (stock agent)\|Dual momentum]] | Rotation | +6.7% | 0.51 | -34% | +5.7% | $10,000 |
| [[Dip buyer (stock agent)\|Dip buyer]] | Mean reversion | +6.3% | 0.38 | -45% | +2.8% | $10,000 |
| [[Momentum leaders (stock agent)\|Momentum leaders]] | Momentum | +5.6% | 0.37 | -38% | -8.8% | $10,000 |

More: [[Stock leaderboard]] · [[Stock reviews]] · [[Stock years]] · [[Testing the learning rule]]

Data: daily prices for 697 stocks and funds since 2005 (every S&P 500 member since 2005 that free
data still has, plus ETFs). Missing delisted stocks flatter stock-picking results a little ([[Survivorship bias]]).

<!-- stockweb -->
## Background
[[Stock market web]] · [[Stock sectors]] · [[Major companies]] · [[US market events]] · [[Stock market cycles]] · [[Markets and the economy]] · [[Stock findings]]
<!-- /stockweb -->
