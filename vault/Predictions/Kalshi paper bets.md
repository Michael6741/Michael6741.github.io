---
type: forecast
updated: 2027-01-02T07:33:42+00:00
tags: [kalshi, paper]
---
# Kalshi paper bets

*Rewritten every hour by `bot/kalshi_bets.py`: hand edits here are lost.*

Our forecasters' **paper** bets against Kalshi's real prices for Bitcoin and Ether. No account, no money: each bet is written down at the price Kalshi was really showing (the ask, plus Kalshi's fee) and settled from Kalshi's own result. A winning contract pays $1. Bets are P$10 each. The forecaster bettors bet only when their chance beats the price plus the fee by at least 3 cents; the "Sim" bettors follow rules picked by the [[Kalshi betting simulation]] on Kalshi's past markets.

- Last run 2027-01-02T07:33 UTC on GitHub Actions 1000005985: looked at 96 markets, placed 12 bets, settled 13.

| Bettor | Bets | Settled | Hit rate | Staked | Profit | Return | Brier ours | Brier Kalshi |
|---|---|---|---|---|---|---|---|---|
| Forecaster | 2657 | 2644 | 42% | $26,934.67 | -$1,883.67 | -7.0% | 0.1637 | 0.1547 |
| Forecaster + agents' lean | 4115 | 4086 | 43% | $41,476.67 | -$4,738.67 | -11.4% | 0.1799 | 0.1583 |
| Sim candidate (unproven) | 29 | 29 | 3% | $305.68 | -$215.68 | -70.6% | 0.0465 | 0.0427 |
| Sim pick 1 (passed) | 76 | 59 | 10% | $624.04 | -$27.04 | -4.3% | 0.0862 | 0.087 |
| Sim pick 2 (passed) | 50 | 28 | 7% | $295.80 | -$118.80 | -40.2% | 0.0691 | 0.0636 |

**Bar before any Kalshi demo test** (from [[2026-12-08 Forecast lab review]]): 4719 of 500 settled markets, 17 of 30 days, our Brier below Kalshi's, and a profit after fees. Even then, a demo test needs Mikey's yes.

Reading the numbers: Brier is the average squared gap between a forecast and what happened (lower is better). "Brier Kalshi" scores Kalshi's own mid price on the same bets, so it is the number to beat. Many markets share the same price move (one day's ladder all moves together), so a few hundred bets are far fewer independent tests than they look.

See also: [[Kalshi betting simulation]] · [[Forecast now]] · [[BTC and ETH forecaster]] · [[Kalshi crypto markets]] · [[Kalshi demo bot]] · [[Prediction market]] · [[Home]]
