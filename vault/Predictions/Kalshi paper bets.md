---
type: forecast
updated: 2027-01-02T00:33:52+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2027-01-02T00:33 UTC on GitHub Actions 1000005931: looked at 96 markets, placed 40 bets, settled 26.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 2632 | 2608 | 42% | $26,571.35 | -$1,854.35 | -7.0% | 0.1643 | 0.1551 |
| Forecaster + agents' lean | 4057 | 4022 | 43% | $40,828.06 | -$4,641.06 | -11.4% | 0.1806 | 0.1588 |
| Sim candidate (unproven) | 29 | 29 | 3% | $305.68 | -$215.68 | -70.6% | 0.0465 | 0.0427 |
| Sim pick 1 (passed) | 75 | 59 | 10% | $624.04 | -$27.04 | -4.3% | 0.0862 | 0.087 |
| Sim pick 2 (passed) | 50 | 28 | 7% | $295.80 | -$118.80 | -40.2% | 0.0691 | 0.0636 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 4646 of 500 settled markets, 16 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
