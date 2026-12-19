---
type: forecast
updated: 2026-12-19T01:34:11+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-19T01:34 UTC on GitHub Actions 1000003059: looked at 96 markets, placed 34 bets, settled 14.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 442 | 408 | 51% | $4,126.99 | $688.01 | +16.7% | 0.1697 | 0.1708 |
| Forecaster + agents' lean | 764 | 714 | 46% | $7,211.97 | -$769.97 | -10.7% | 0.1906 | 0.1714 |
| Sim candidate (unproven) | 17 | 13 | 8% | $137.05 | -$47.05 | -34.3% | 0.0719 | 0.0744 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 843 of 500 settled markets, 2 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
