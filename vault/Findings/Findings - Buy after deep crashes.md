---
type: "finding"
agent: "Buy after deep crashes"
db_trades: 40898
win_bull: 0.239
win_bear: 0.076
tags: [finding, mean-reversion]
---
# Findings - Buy after deep crashes

What the [[Trade database]] says about [[Buy after deep crashes agent|Buy after deep crashes]] ([[Buy after deep crashes]] in the shootout), across all its settings, add-ons and coins.

- 40,898 completed trades; 16% made money; median trade -2.9%, median hold 4 days
- [[Findings - Bull markets|Bull markets]]: 24% won (median -2.5%); [[Findings - Bear markets|bear markets]]: 8% won (median -3.3%)
- By [[Volatility]]: calm 23%, normal 16%, wild 15% won ([[Findings - Calm and wild markets]])
- By add-on ([[Overlay (add-on)]]): both 16%, none 57%, trend200 13%, vol40 73% won

## By coin
| Coin | Trades | Won | Median trade | Won in bull | Won in bear |
|---|---|---|---|---|---|
| [[ETH]] | 930 | 40% | -1.4% | 51% | 26% |
| [[BTC]] | 1,398 | 35% | -2.0% | 40% | 25% |
| [[HBAR]] | 910 | 25% | -2.5% | 31% | 14% |
| [[SOL]] | 766 | 25% | -2.2% | 24% | 26% |
| [[ADA]] | 1,006 | 24% | -3.3% | 69% | 3% |
| [[TRX]] | 1,002 | 23% | -2.5% | 32% | 14% |
| [[BNB]] | 1,292 | 21% | -2.4% | 21% | 21% |
| [[NEO]] | 1,300 | 19% | -2.7% | 26% | 8% |
| [[ICP]] | 1,034 | 9% | -3.3% | 18% | 5% |
| [[UNI]] | 1,658 | 7% | -3.4% | 19% | 2% |
| [[DOT]] | 1,202 | 4% | -3.6% | 14% | 1% |

## Best settings (at least 100 trades)
- {"dd": 0.5, "hold": 90} with none: 121 trades, 57% won
- {"dd": 0.5, "hold": 90} with vol40: 121 trades, 69% won
- {"dd": 0.7, "hold": 90} with none: 119 trades, 56% won

Indicators: [[Drawdown from high]] · [[Overlay (add-on)]] · Family: [[Mean reversion]]
All findings: [[Findings]] · [[Smarter agents]]
