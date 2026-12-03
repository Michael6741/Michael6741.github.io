---
type: "finding"
agent: "Moving-average crossover"
db_trades: 99642
win_bull: 0.422
win_bear: 0.11
tags: [finding, trend]
---
# Findings - Moving-average crossover

What the [[Trade database]] says about [[Moving-average crossover agent|Moving-average crossover]] ([[Moving-average crossover]] in the shootout), across all its settings, add-ons and coins.

- 99,642 completed trades; 29% made money; median trade -3.1%, median hold 15 days
- [[Findings - Bull markets|Bull markets]]: 42% won (median -1.6%); [[Findings - Bear markets|bear markets]]: 11% won (median -4.7%)
- By [[Volatility]]: calm 38%, normal 30%, wild 27% won ([[Findings - Calm and wild markets]])
- By add-on ([[Overlay (add-on)]]): both 25%, none 33%, trend200 22%, vol40 36% won

## By coin
| Coin | Trades | Won | Median trade | Won in bull | Won in bear |
|---|---|---|---|---|---|
| [[ETH]] | 3,414 | 47% | -0.8% | 64% | 21% |
| [[BTC]] | 5,324 | 40% | -1.8% | 51% | 13% |
| [[TRX]] | 3,570 | 37% | -1.7% | 49% | 22% |
| [[SOL]] | 2,298 | 35% | -2.8% | 44% | 13% |
| [[HBAR]] | 2,444 | 33% | -2.6% | 49% | 12% |
| [[NEO]] | 3,072 | 32% | -2.8% | 47% | 11% |
| [[ADA]] | 2,768 | 32% | -3.3% | 64% | 9% |
| [[LINK]] | 3,886 | 31% | -3.0% | 46% | 7% |
| [[UNI]] | 3,062 | 19% | -3.6% | 39% | 6% |
| [[ICP]] | 2,060 | 18% | -3.9% | 32% | 11% |
| [[DOT]] | 2,328 | 18% | -4.0% | 43% | 7% |

## Best settings (at least 100 trades)
- {"fast": 20, "slow": 100} with none: 577 trades, 35% won
- {"fast": 30, "slow": 100} with none: 526 trades, 35% won
- {"fast": 10, "slow": 50} with none: 1,134 trades, 37% won

Indicators: [[Simple moving average]] · [[Moving-average crossover rule]] · [[Crossover]] · Family: [[Trend following]]
All findings: [[Findings]] · [[Smarter agents]]
