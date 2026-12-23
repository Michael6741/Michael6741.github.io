---
type: forecast
updated: 2026-12-23T10:13:50+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-23T10:13 UTC on GitHub Actions 1000003963: looked at 64 markets, placed 24 bets, settled 23.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 1204 | 1162 | 45% | $11,825.55 | $1,091.45 | +9.2% | 0.1674 | 0.1623 |
| Forecaster + agents' lean | 1889 | 1836 | 44% | $18,617.70 | -$1,434.70 | -7.7% | 0.1874 | 0.1674 |
| Sim candidate (unproven) | 29 | 28 | 4% | $295.05 | -$205.05 | -69.5% | 0.048 | 0.044 |
| Sim pick 1 (passed) | 13 | 0 | – | $0.00 | $0.00 | – | – | – |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 2163 of 500 settled markets, 7 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
