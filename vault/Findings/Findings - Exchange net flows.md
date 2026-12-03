---
type: "finding"
agent: "Exchange net flows"
db_trades: 3398
win_bull: 0.568
win_bear: 0.375
tags: [finding, on-chain]
---
# Findings - Exchange net flows

What the [[Trade database]] says about [[Exchange net flows agent|Exchange net flows]] ([[Exchange net flows]] in the shootout), across all its settings, add-ons and coins.

- 3,398 completed trades; 53% made money; median trade +0.3%, median hold 4 days
- [[Findings - Bull markets|Bull markets]]: 57% won (median +0.8%); [[Findings - Bear markets|bear markets]]: 37% won (median -1.2%)
- By [[Volatility]]: calm 49%, normal 53%, wild 58% won ([[Findings - Calm and wild markets]])
- By add-on ([[Overlay (add-on)]]): both 51%, none 54%, trend200 51%, vol40 54% won

## By coin
| Coin | Trades | Won | Median trade | Won in bull | Won in bear |
|---|---|---|---|---|---|
| [[BTC]] | 3,398 | 53% | +0.3% | 57% | 37% |

## Best settings (at least 100 trades)
- {"n": 60} with none: 100 trades, 58% won
- {"n": 30} with none: 150 trades, 53% won
- {"n": 30} with trend200: 110 trades, 48% won

Indicators: [[Exchange net flow]] · Family: [[On-chain data]]
All findings: [[Findings]] · [[Smarter agents]]
