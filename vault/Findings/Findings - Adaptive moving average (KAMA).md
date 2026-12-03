---
type: "finding"
agent: "Adaptive moving average (KAMA)"
db_trades: 128928
win_bull: 0.321
win_bear: 0.1
tags: [finding, trend]
---
# Findings - Adaptive moving average (KAMA)

What the [[Trade database]] says about [[Adaptive moving average (KAMA) agent|Adaptive moving average (KAMA)]] ([[Adaptive moving average (KAMA)]] in the shootout), across all its settings, add-ons and coins.

- 128,928 completed trades; 22% made money; median trade -2.1%, median hold 3 days
- [[Findings - Bull markets|Bull markets]]: 32% won (median -1.6%); [[Findings - Bear markets|bear markets]]: 10% won (median -2.7%)
- By [[Volatility]]: calm 29%, normal 23%, wild 21% won ([[Findings - Calm and wild markets]])
- By add-on ([[Overlay (add-on)]]): both 23%, none 22%, trend200 22%, vol40 23% won

## By coin
| Coin | Trades | Won | Median trade | Won in bull | Won in bear |
|---|---|---|---|---|---|
| [[ETH]] | 5,598 | 30% | -1.7% | 40% | 12% |
| [[BTC]] | 8,298 | 29% | -1.6% | 35% | 13% |
| [[ZEC]] | 4,384 | 27% | -2.1% | 37% | 11% |
| [[BNB]] | 5,170 | 25% | -1.7% | 31% | 9% |
| [[ADA]] | 3,894 | 25% | -2.1% | 43% | 12% |
| [[DOGE]] | 4,124 | 25% | -1.9% | 37% | 14% |
| [[SOL]] | 3,622 | 24% | -2.0% | 31% | 10% |
| [[LINK]] | 5,194 | 24% | -2.2% | 31% | 10% |
| [[HBAR]] | 3,694 | 19% | -2.3% | 31% | 7% |
| [[EOS]] | 4,036 | 18% | -2.4% | 30% | 8% |
| [[XRP]] | 4,866 | 15% | -2.2% | 18% | 11% |

## Best settings (at least 100 trades)
- {"er_n": 40, "slow": 100} with none: 2,877 trades, 19% won
- {"er_n": 40, "slow": 60} with none: 3,069 trades, 19% won
- {"er_n": 40, "slow": 100} with trend200: 2,017 trades, 19% won

Indicators: [[KAMA indicator]] · [[Efficiency ratio]] · Family: [[Trend following]]
All findings: [[Findings]] · [[Smarter agents]]
