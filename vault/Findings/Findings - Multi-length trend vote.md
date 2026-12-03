---
type: "finding"
agent: "Multi-length trend vote"
db_trades: 100596
win_bull: 0.266
win_bear: 0.061
tags: [finding, trend]
---
# Findings - Multi-length trend vote

What the [[Trade database]] says about [[Multi-length trend vote agent|Multi-length trend vote]] ([[Multi-length trend vote]] in the shootout), across all its settings, add-ons and coins.

- 100,596 completed trades; 15% made money; median trade -1.2%, median hold 3 days
- [[Findings - Bull markets|Bull markets]]: 27% won (median -1.0%); [[Findings - Bear markets|bear markets]]: 6% won (median -1.3%)
- By [[Volatility]]: calm 22%, normal 14%, wild 14% won ([[Findings - Calm and wild markets]])
- By add-on ([[Overlay (add-on)]]): both 17%, none 14%, trend200 15%, vol40 15% won

## By coin
| Coin | Trades | Won | Median trade | Won in bull | Won in bear |
|---|---|---|---|---|---|
| [[BTC]] | 4,886 | 20% | -0.9% | 28% | 8% |
| [[ETH]] | 3,462 | 19% | -1.0% | 35% | 7% |
| [[BNB]] | 3,306 | 18% | -1.0% | 24% | 8% |
| [[ZEC]] | 3,416 | 18% | -1.3% | 31% | 6% |
| [[LINK]] | 3,462 | 17% | -1.4% | 31% | 5% |
| [[SOL]] | 2,414 | 17% | -1.3% | 25% | 8% |
| [[TRX]] | 3,344 | 16% | -0.9% | 29% | 6% |
| [[DOGE]] | 3,234 | 16% | -1.0% | 30% | 7% |
| [[UNI]] | 2,760 | 12% | -1.5% | 34% | 3% |
| [[DOT]] | 2,548 | 10% | -1.3% | 38% | 5% |
| [[FIL]] | 4,530 | 10% | -1.6% | 18% | 4% |

## Best settings (at least 100 trades)
- {"lengths": [20, 50, 100]} with trend200: 1,742 trades, 15% won
- {"lengths": [20, 50, 100, 200]} with trend200: 1,423 trades, 13% won
- {"lengths": [50, 100, 200]} with both: 1,423 trades, 16% won

Indicators: [[Simple moving average]] · Family: [[Trend following]]
All findings: [[Findings]] · [[Smarter agents]]
