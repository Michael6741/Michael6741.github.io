---
type: "finding"
agent: "ETH-BTC rotation"
db_trades: 6434
win_bull: 0.489
win_bear: 0.3
tags: [finding, cross-asset]
---
# Findings - ETH-BTC rotation

What the [[Trade database]] says about [[ETH-BTC rotation agent|ETH-BTC rotation]] ([[ETH-BTC rotation]] in the shootout), across all its settings, add-ons and coins.

- 6,434 completed trades; 44% made money; median trade -0.8%, median hold 4 days
- [[Findings - Bull markets|Bull markets]]: 49% won (median -0.1%); [[Findings - Bear markets|bear markets]]: 30% won (median -2.3%)
- By [[Volatility]]: calm 36%, normal 44%, wild 52% won ([[Findings - Calm and wild markets]])
- By add-on ([[Overlay (add-on)]]): both 44%, none 42%, trend200 43%, vol40 45% won

## By coin
| Coin | Trades | Won | Median trade | Won in bull | Won in bear |
|---|---|---|---|---|---|
| ETH/BTC pair | 6,434 | 44% | -0.8% | 49% | 30% |

## Best settings (at least 100 trades)
- {"lookback": 180} with trend200: 108 trades, 31% won
- {"lookback": 180} with none: 103 trades, 39% won
- {"lookback": 90} with trend200: 134 trades, 40% won

Indicators: [[Lookback period]] · [[Rate of change]] · [[Overlay (add-on)]] · Family: [[ETH-BTC ratio]]
All findings: [[Findings]] · [[Smarter agents]]
