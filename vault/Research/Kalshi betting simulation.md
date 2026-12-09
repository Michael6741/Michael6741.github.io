---
type: research
updated: 2026-12-09
tags: [research, kalshi, forecasting]
---
# Kalshi betting simulation

*Rewritten by `bot/kalshi_sim.py` each time the simulation runs: hand edits here are lost.*

Replayed 65,743 settled Kalshi Bitcoin/Ether markets (5,608 settle times, 2026-10-10 to 2026-12-08) at Kalshi's real bid and ask, with fees. 1,560 betting rules were tried; each bets P$10 the first time it fires on a market. Rules were chosen on days before 2026-11-15 and judged on the days after, which they never saw.

## The answer

- **No rule passed the bar.** Nothing made money reliably on the unseen days once fees and the spread were paid.
- 120 of 945 rules with enough bets made money on the unseen days. Without fees, luck alone would give about half; the fee and spread push most rules below zero.
- Kalshi's own price vs our forecaster on every price snapshot (322,708): Brier 0.1079 for Kalshi, 0.1126 for the forecaster (lower is better).

| Rule | Chosen on (older days) | Judged on (newer days) |
|---|---|---|
| Our live 'Forecaster' bettor's rule | 14567 bets / 2955 settle times, 53% won, -8.3% return, t -5.01 | 10796 bets / 1842 settle times, 51% won, -11.4% return, t -5.3 |

## Best rules on the older days, and what they did next

| Rule | Older days | Newer days |
|---|---|---|
| buy NO when YES costs 85-95¢, 30h+, above+below | 78 bets / 10 settle times, 41% won, +210.1% return, t 2.59 | 30 bets / 6 settle times, 40% won, +337.1% return, t 1.58 |
| buy NO when YES costs 75-90¢, 30h+, above+below | 77 bets / 10 settle times, 49% won, +144.8% return, t 2.91 | 35 bets / 6 settle times, 49% won, +186.7% return, t 2.36 |
| buy NO when YES costs 85-95¢, 12-30h, above+below | 349 bets / 69 settle times, 22% won, +113.8% return, t 2.06 | 221 bets / 45 settle times, 17% won, +52.8% return, t 1.17 |
| buy NO when YES costs 75-90¢, 12-30h, above+below | 326 bets / 70 settle times, 29% won, +58.9% return, t 1.68 | 239 bets / 45 settle times, 24% won, +23.3% return, t 0.7 |
| buy YES when YES costs 2-10¢, 30h+, range | 94 bets / 10 settle times, 11% won, +58.0% return, t 2.14 | 35 bets / 6 settle times, 14% won, +210.6% return, t 1.9 |
| buy NO when YES costs 85-95¢, 2-12h, above+below+range | 347 bets / 74 settle times, 16% won, +56.3% return, t 1.31 | 261 bets / 52 settle times, 15% won, +31.2% return, t 0.84 |
| buy NO when YES costs 85-95¢, 2-12h, above+below | 345 bets / 72 settle times, 16% won, +55.1% return, t 1.28 | 257 bets / 48 settle times, 14% won, +27.4% return, t 0.73 |
| forecaster, edge 2¢, 12-30h, above+below, pays 5-95¢, NO only | 342 bets / 65 settle times, 67% won, +38.9% return, t 1.43 | 192 bets / 38 settle times, 64% won, -13.1% return, t -1.32 |
| buy YES when YES costs 2-10¢, 30h+, above+below+range | 107 bets / 15 settle times, 9% won, +38.8% return, t 1.4 | 38 bets / 7 settle times, 16% won, +268.3% return, t 2.48 |
| forecaster, edge 2¢, 12-30h, above+below+range, pays 5-95¢, NO only | 382 bets / 88 settle times, 68% won, +34.5% return, t 1.41 | 225 bets / 59 settle times, 65% won, -12.5% return, t -1.47 |

## Now betting on paper

- **Sim candidate** (unproven): buy NO when YES costs 85-95¢, 12-30h, above+below. Shown with the other bettors in [[Kalshi paper bets]].

## Caveats

- Prices are Kalshi's best bid/ask at the end of each hour (the first minutes for hourly markets), not every tick, and assume our P$10 would fill at that price.
- Bets on one settle time share one price move: a single big day can make a rule look good.
- Paper only. A rule that passes still needs the demo-bot bar in [[Kalshi demo bot]] and Mikey's yes.

Related: [[Kalshi paper bets]] · [[Kalshi crypto markets]] · [[BTC and ETH forecaster]] · [[Forecast lab (Dec 2026)]] · [[Home]]
