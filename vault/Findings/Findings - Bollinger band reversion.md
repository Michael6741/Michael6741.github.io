---
type: "finding"
agent: "Bollinger band reversion"
db_trades: 37890
win_bull: 0.739
win_bear: 0.455
tags: [finding, mean-reversion]
---
# Findings - Bollinger band reversion

What the [[Trade database]] says about [[Bollinger band reversion agent|Bollinger band reversion]] ([[Bollinger band reversion]] in the shootout), across all its settings, add-ons and coins.

- 37,890 completed trades; 55% made money; median trade +1.0%, median hold 9 days
- [[Findings - Bull markets|Bull markets]]: 74% won (median +3.3%); [[Findings - Bear markets|bear markets]]: 46% won (median -1.0%)
- By [[Volatility]]: calm 63%, normal 56%, wild 54% won ([[Findings - Calm and wild markets]])
- By add-on ([[Overlay (add-on)]]): both 43%, none 60%, trend200 43%, vol40 61% won

## By coin
| Coin | Trades | Won | Median trade | Won in bull | Won in bear |
|---|---|---|---|---|---|
| [[BTC]] | 2,548 | 64% | +1.8% | 81% | 42% |
| [[XMR]] | 1,418 | 62% | +2.4% | 70% | 46% |
| [[SOL]] | 942 | 61% | +2.6% | 65% | 58% |
| [[AAVE]] | 918 | 60% | +1.6% | 79% | 51% |
| [[TRX]] | 1,272 | 60% | +1.3% | 78% | 48% |
| [[ICP]] | 652 | 59% | +2.4% | 81% | 54% |
| [[BNB]] | 1,404 | 58% | +1.4% | 69% | 46% |
| [[ETH]] | 1,676 | 57% | +1.5% | 84% | 44% |
| [[DOGE]] | 1,298 | 48% | -0.6% | 60% | 43% |
| [[UNI]] | 976 | 47% | -1.1% | 90% | 42% |
| [[AVAX]] | 846 | 46% | -1.3% | 77% | 40% |

## Best settings (at least 100 trades)
- {"k": 3.0, "n": 50} with none: 236 trades, 55% won
- {"k": 3.0, "n": 20} with none: 277 trades, 65% won
- {"k": 2.5, "n": 50} with none: 438 trades, 54% won

Indicators: [[Bollinger Bands]] · [[Standard deviation]] · Family: [[Mean reversion]]
All findings: [[Findings]] · [[Smarter agents]]
