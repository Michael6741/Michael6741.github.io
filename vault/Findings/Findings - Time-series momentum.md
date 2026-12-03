---
type: "finding"
agent: "Time-series momentum"
db_trades: 110842
win_bull: 0.378
win_bear: 0.198
tags: [finding, trend]
---
# Findings - Time-series momentum

What the [[Trade database]] says about [[Time-series momentum agent|Time-series momentum]] ([[Time-series momentum]] in the shootout), across all its settings, add-ons and coins.

- 110,842 completed trades; 29% made money; median trade -1.8%, median hold 3 days
- [[Findings - Bull markets|Bull markets]]: 38% won (median -1.1%); [[Findings - Bear markets|bear markets]]: 20% won (median -2.4%)
- By [[Volatility]]: calm 35%, normal 30%, wild 28% won ([[Findings - Calm and wild markets]])
- By add-on ([[Overlay (add-on)]]): both 27%, none 30%, trend200 25%, vol40 32% won

## By coin
| Coin | Trades | Won | Median trade | Won in bull | Won in bear |
|---|---|---|---|---|---|
| [[ETH]] | 4,588 | 37% | -1.0% | 45% | 26% |
| [[BTC]] | 6,324 | 35% | -1.0% | 40% | 24% |
| [[TRX]] | 4,464 | 34% | -1.2% | 41% | 25% |
| [[SOL]] | 2,668 | 33% | -1.7% | 40% | 22% |
| [[BNB]] | 4,368 | 32% | -1.2% | 35% | 23% |
| [[ADA]] | 3,304 | 32% | -1.6% | 48% | 21% |
| [[NEO]] | 3,542 | 32% | -1.7% | 43% | 21% |
| [[LINK]] | 4,316 | 31% | -1.9% | 40% | 19% |
| [[ALGO]] | 3,058 | 25% | -2.6% | 38% | 17% |
| [[UNI]] | 2,920 | 24% | -2.3% | 37% | 16% |
| [[DOT]] | 2,510 | 23% | -2.3% | 40% | 17% |

## Best settings (at least 100 trades)
- {"lookback": 365} with vol40: 799 trades, 33% won
- {"lookback": 270} with vol40: 1,064 trades, 31% won
- {"lookback": 30} with none: 3,574 trades, 31% won

Indicators: [[Lookback period]] · [[Rate of change]] · Family: [[Trend following]]
All findings: [[Findings]] · [[Smarter agents]]
