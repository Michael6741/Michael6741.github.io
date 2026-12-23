---
type: forecast
updated: 2026-12-23T16:33:55+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-23T16:33 UTC on GitHub Actions 1000004022: looked at 64 markets, placed 17 bets, settled 31.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 1266 | 1221 | 44% | $12,431.63 | $845.37 | +6.8% | 0.1658 | 0.1601 |
| Forecaster + agents' lean | 1972 | 1915 | 43% | $19,425.53 | -$1,785.53 | -9.2% | 0.1849 | 0.1646 |
| Sim candidate (unproven) | 29 | 28 | 4% | $295.05 | -$205.05 | -69.5% | 0.048 | 0.044 |
| Sim pick 1 (passed) | 17 | 0 | – | $0.00 | $0.00 | – | – | – |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 2248 of 500 settled markets, 7 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
