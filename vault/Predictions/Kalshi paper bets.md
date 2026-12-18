---
type: forecast
updated: 2026-12-18T18:33:56+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2026-12-18T18:33 UTC on GitHub Actions 1000003000: looked at 32 markets, placed 10 bets, settled 12.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 376 | 341 | 54% | $3,443.55 | $776.45 | +22.6% | 0.175 | 0.1774 |
| Forecaster + agents' lean | 676 | 631 | 47% | $6,371.72 | -$436.72 | -6.9% | 0.1905 | 0.1719 |
| Sim candidate (unproven) | 13 | 5 | 20% | $52.71 | $37.29 | +70.8% | 0.171 | 0.1689 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 734 of 500 settled markets, 2 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
