---
type: "research"
tags: ['stocks', 'research']
---
# Testing the learning rule

Before trusting a learning loop, replay it: start in 2011 with the S&P 500 as champion and let the quarterly
reviews run, each one seeing only the past. Here is every version of the bar that was tried (re-run each quarter).

| Version of the bar | Per year | Sharpe | Worst drop | Switches | Champion today |
|---|---|---|---|---|---|
| First draft: 5-year window, drop vs champion | +5.7% | 0.71 | -21% | 3 | Stock Twin Trend |
| 5-year window, drop vs champion, most years | +4.8% | 0.63 | -25% | 3 | Stock Twin Trend |
| 5-year window, drop vs S&P 500, most years | +7.9% | 0.60 | -34% | 14 | S&P 500 buy and hold |
| 10-year window, drop vs champion, most years | +5.1% | 0.73 | -24% | 2 | Stock Twin Trend |
| 10-year window, drop vs S&P 500, most years (in use) | +8.1% | 0.76 | -24% | 2 | S&P 500 buy and hold |
| All history, drop vs S&P 500, most years | +4.1% | 0.64 | -24% | 1 | All-weather mix |
| *Just holding the S&P 500* | +13.6% | 0.83 | -34% | 0 | |

**What it means.** Every version lost to simply holding the S&P 500, on return and on return per unit of risk.
The reviews in early 2011 judged agents on a window that contained the 2008 crash, so defensive mixes looked
best, and then bonds and gold lagged a 15-year stock bull market. The version in use was picked after seeing this
table, so treat it as a hypothesis the live paper record still has to confirm ([[Overfitting]]).

That is why layer 3 exists ([[How the stock side learns]]): the Alpaca account only follows a champion other than
the S&P 500 once switching has proved itself. Until then it holds the S&P 500, and the agents keep competing on paper.

Lesson: [[Lesson - Stock switching lost to holding the S&P 500]]
