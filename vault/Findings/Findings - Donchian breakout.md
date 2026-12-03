---
type: "finding"
agent: "Donchian breakout"
db_trades: 79196
win_bull: 0.479
win_bear: 0.184
tags: [finding, trend]
---
# Findings - Donchian breakout

What the [[Trade database]] says about [[Donchian breakout agent|Donchian breakout]] ([[Donchian breakout]] in the shootout), across all its settings, add-ons and coins.

- 79,196 completed trades; 39% made money; median trade -1.9%, median hold 8 days
- [[Findings - Bull markets|Bull markets]]: 48% won (median -0.5%); [[Findings - Bear markets|bear markets]]: 18% won (median -3.9%)
- By [[Volatility]]: calm 45%, normal 39%, wild 39% won ([[Findings - Calm and wild markets]])
- By add-on ([[Overlay (add-on)]]): both 38%, none 40%, trend200 36%, vol40 42% won

## By coin
| Coin | Trades | Won | Median trade | Won in bull | Won in bear |
|---|---|---|---|---|---|
| [[ETH]] | 3,826 | 53% | +0.7% | 59% | 33% |
| [[SOL]] | 2,104 | 53% | +1.1% | 60% | 31% |
| [[BTC]] | 5,398 | 51% | +0.3% | 56% | 26% |
| [[NEAR]] | 1,726 | 46% | -1.3% | 60% | 16% |
| [[BNB]] | 3,194 | 43% | -1.2% | 45% | 29% |
| [[DOGE]] | 2,382 | 43% | -1.3% | 57% | 21% |
| [[AVAX]] | 1,646 | 43% | -1.4% | 60% | 23% |
| [[LINK]] | 3,322 | 43% | -1.6% | 50% | 14% |
| [[ATOM]] | 2,546 | 29% | -3.3% | 38% | 12% |
| [[FIL]] | 2,720 | 29% | -3.3% | 39% | 8% |
| [[ICP]] | 1,418 | 26% | -2.8% | 33% | 18% |

## Best settings (at least 100 trades)
- {"entry": 100, "exit": 50} with none: 368 trades, 43% won
- {"entry": 200, "exit": 50} with none: 246 trades, 39% won
- {"entry": 200, "exit": 50} with trend200: 262 trades, 37% won

Indicators: [[Donchian channel]] · Family: [[Trend following]]
All findings: [[Findings]] · [[Smarter agents]]
