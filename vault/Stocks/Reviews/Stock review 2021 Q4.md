---
type: "stock-review"
date: "2021-10-01"
changed: "yes"
champion: "S&P 500 buy and hold"
tags: ['review', 'stocks']
---
# Stock review 2021 Q4

Run on 2021-10-01 with only the data before that day. **Changed:** [[All-weather mix (stock agent)|All-weather mix]] → [[S&P 500 buy and hold (stock agent)|S&P 500 buy and hold]] (`default`)

| Agent | Sharpe | Years won vs champion | Worst drop | Triple costs | One day late | Median setting | Result |
|---|---|---|---|---|---|---|---|
| [[S&P 500 buy and hold (stock agent)\|S&P 500 buy and hold]] | 1.01 | 60% | -34% | 1.01 | 1.01 | 1.01 | **passes** |
| [[Jobs + trend (stock agent)\|Jobs + trend]] | 0.91 | 60% | -34% | 0.90 | 0.89 | 0.98 | Sharpe not high enough |
| [[S&P 500 trend switch (stock agent)\|S&P 500 trend switch]] | 0.90 | 30% | -21% | 0.87 | 0.89 | 0.89 | Sharpe not high enough, lost most single years |
| [[Equal-weight S&P 500 (stock agent)\|Equal-weight S&P 500]] | 0.90 | 50% | -23% | 0.87 | 0.91 | 0.92 | Sharpe not high enough, lost most single years, fails with triple costs |
| [[Jobs + trend 1.5x (stock agent)\|Jobs + trend 1.5x]] | 0.89 | 50% | -47% | 0.87 | 0.86 | 0.95 | Sharpe not high enough, lost most single years, worst drop too big, fails one day late |
| [[All-weather mix (stock agent)\|All-weather mix]] | 0.87 | 0% | -10% | 0.84 | 0.86 | 0.84 | champion |
| [[Momentum + calm blend (stock agent)\|Momentum + calm blend]] | 0.84 | 50% | -18% | 0.74 | 0.83 | 0.85 | Sharpe not high enough, lost most single years, fails with triple costs, fails one day late, other settings weaker |
| [[Nasdaq trend switch (stock agent)\|Nasdaq trend switch]] | 0.81 | 50% | -31% | 0.77 | 0.95 | 0.93 | Sharpe not high enough, lost most single years, fails with triple costs |
| [[Steady momentum (stock agent)\|Steady momentum]] | 0.77 | 20% | -21% | 0.63 | 0.76 | 0.69 | Sharpe not high enough, lost most single years, fails with triple costs, fails one day late, other settings weaker |
| [[Calm Compounder (stock agent)\|Calm Compounder]] | 0.76 | 40% | -16% | 0.65 | 0.76 | 0.93 | Sharpe not high enough, lost most single years, fails with triple costs, fails one day late |
| [[Sector rotation (stock agent)\|Sector rotation]] | 0.72 | 20% | -21% | 0.60 | 0.74 | 0.69 | Sharpe not high enough, lost most single years, fails with triple costs, fails one day late, other settings weaker |
| [[Dip buyer (stock agent)\|Dip buyer]] | 0.71 | 50% | -38% | -0.03 | 0.63 | 0.53 | Sharpe not high enough, lost most single years, worst drop too big, fails with triple costs, fails one day late, other settings weaker |
| [[Momentum leaders (stock agent)\|Momentum leaders]] | 0.70 | 20% | -25% | 0.57 | 0.72 | 0.67 | Sharpe not high enough, lost most single years, fails with triple costs, fails one day late, other settings weaker |
| [[Stock Twin Trend (stock agent)\|Stock Twin Trend]] | 0.67 | 30% | -23% | 0.50 | 0.81 | 0.73 | Sharpe not high enough, lost most single years, fails with triple costs, fails one day late, other settings weaker |
| [[Dual momentum (stock agent)\|Dual momentum]] | 0.55 | 50% | -34% | 0.48 | 0.56 | 0.55 | Sharpe not high enough, lost most single years, fails with triple costs, fails one day late, other settings weaker |

Window: up to 10 years of out-of-sample records. Bar: [[How the stock side learns]]. In [[Stocks in 2021]].
← [[Stock review 2021 Q3]] · [[Stock review 2022 Q1]] →
