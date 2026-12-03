---
type: "finding"
agent: "Moving-average filter"
db_trades: 179402
win_bull: 0.329
win_bear: 0.125
tags: [finding, trend]
---
# Findings - Moving-average filter

What the [[Trade database]] says about [[Moving-average filter agent|Moving-average filter]] ([[Moving-average filter]] in the shootout), across all its settings, add-ons and coins.

- 179,402 completed trades; 23% made money; median trade -2.0%, median hold 3 days
- [[Findings - Bull markets|Bull markets]]: 33% won (median -1.5%); [[Findings - Bear markets|bear markets]]: 13% won (median -2.5%)
- By [[Volatility]]: calm 30%, normal 23%, wild 22% won ([[Findings - Calm and wild markets]])
- By add-on ([[Overlay (add-on)]]): both 23%, none 23%, trend200 22%, vol40 24% won

## By coin
| Coin | Trades | Won | Median trade | Won in bull | Won in bear |
|---|---|---|---|---|---|
| [[BTC]] | 10,242 | 30% | -1.5% | 36% | 16% |
| [[ETH]] | 7,500 | 28% | -1.6% | 39% | 14% |
| [[SOL]] | 4,532 | 27% | -2.1% | 33% | 16% |
| [[BNB]] | 6,506 | 27% | -1.6% | 30% | 15% |
| [[ZEC]] | 6,356 | 26% | -2.2% | 36% | 13% |
| [[LINK]] | 6,914 | 26% | -2.1% | 37% | 11% |
| [[NEAR]] | 3,992 | 25% | -2.2% | 40% | 13% |
| [[DOGE]] | 5,764 | 25% | -2.0% | 38% | 16% |
| [[DOT]] | 3,950 | 18% | -2.5% | 35% | 11% |
| [[UNI]] | 4,854 | 18% | -2.5% | 34% | 9% |
| [[FIL]] | 7,116 | 17% | -2.8% | 26% | 8% |

## Best settings (at least 100 trades)
- {"n": 50} with none: 2,916 trades, 20% won
- {"n": 60} with none: 2,594 trades, 19% won
- {"n": 100} with none: 1,956 trades, 16% won

Indicators: [[Simple moving average]] · [[Lookback period]] · [[Overlay (add-on)]] · Family: [[Trend following]]
All findings: [[Findings]] · [[Smarter agents]]
