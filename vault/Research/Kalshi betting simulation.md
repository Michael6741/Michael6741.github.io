---
type: research
updated: 2026-12-23
tags: [research, kalshi, forecasting]
---
# Kalshi betting simulation

*Rewritten by `bot/kalshi_sim.py` each time the simulation runs: hand edits here are lost.*

Replayed 77,193 settled Kalshi Bitcoin/Ether markets (6,596 settle times, 2026-10-10 to 2026-12-23) at Kalshi's real bid and ask, with fees. 1,560 betting rules were tried; each bets P$10 the first time it fires on a market. Rules were chosen on days before 2026-11-24 and judged on the days after, which they never saw.

## The answer

- **1 rule(s) passed** the bar (made money on the unseen days, 30+ bets over 10+ settle times, t-stat 2.0+). With this many rules tried, expect a few to pass by luck: they now bet on paper live, which is the real test.
- 184 of 968 rules with enough bets made money on the unseen days. Without fees, luck alone would give about half; the fee and spread push most rules below zero.
- Kalshi's own price vs our forecaster on every price snapshot (381,083): Brier 0.1078 for Kalshi, 0.1125 for the forecaster (lower is better).

| Rule | Chosen on (older days) | Judged on (newer days) |
|---|---|---|
| Our live 'Forecaster' bettor's rule | 18831 bets / 3660 settle times, 52% won, -9.5% return, t -6.16 | 11109 bets / 2004 settle times, 51% won, -9.3% return, t -4.58 |

## Best rules on the older days, and what they did next

| Rule | Older days | Newer days |
|---|---|---|
| buy NO when YES costs 85-95¢, 30h+, above+below | 93 bets / 12 settle times, 43% won, +271.0% return, t 3.14 | 26 bets / 7 settle times, 23% won, +58.4% return, t 0.91 |
| buy NO when YES costs 75-90¢, 30h+, above+below | 92 bets / 12 settle times, 50% won, +166.8% return, t 3.53 | 38 bets / 7 settle times, 42% won, +88.5% return, t 2.46 |
| buy NO when YES costs 85-95¢, 12-30h, above+below | 430 bets / 86 settle times, 22% won, +107.5% return, t 2.28 | 234 bets / 50 settle times, 11% won, -2.3% return, t -0.06 |
| buy YES when YES costs 2-10¢, 30h+, range | 108 bets / 12 settle times, 11% won, +102.7% return, t 2.45 | 40 bets / 6 settle times, 12% won, +88.1% return, t 2.57 |
| buy YES when YES costs 2-10¢, 30h+, above+below+range | 122 bets / 17 settle times, 10% won, +79.5% return, t 1.93 | 50 bets / 9 settle times, 16% won, +152.8% return, t 2.58 |
| buy NO when YES costs 85-95¢, 2-12h, above+below+range | 447 bets / 92 settle times, 17% won, +62.7% return, t 1.69 | 265 bets / 60 settle times, 8% won, -38.2% return, t -1.55 |
| buy NO when YES costs 85-95¢, 2-12h, above+below | 445 bets / 90 settle times, 16% won, +61.8% return, t 1.66 | 261 bets / 56 settle times, 7% won, -43.1% return, t -1.75 |
| follow a 1.0% move over 4h, 30h+, above+below, pays 5-95¢ | 85 bets / 12 settle times, 58% won, +52.8% return, t 1.63 | 51 bets / 9 settle times, 51% won, +6.4% return, t 0.33 |
| buy NO when YES costs 75-90¢, 12-30h, above+below | 417 bets / 87 settle times, 28% won, +51.9% return, t 1.72 | 248 bets / 51 settle times, 21% won, +5.1% return, t 0.19 |
| follow a 1.0% move over 1h, 30h+, above+below, pays 5-95¢ | 72 bets / 12 settle times, 51% won, +43.1% return, t 1.15 | 50 bets / 9 settle times, 48% won, +4.7% return, t 0.18 |

## Rules that passed

| Rule | Older days | Newer days |
|---|---|---|
| buy YES when YES costs 5-15¢, 30h+, above+below+range | 121 bets / 17 settle times, 8% won, +7.1% return, t 0.3 | 55 bets / 11 settle times, 14% won, +91.3% return, t 2.22 |

## Now betting on paper

- **Sim pick 1** (passed): buy YES when YES costs 5-15¢, 30h+, above+below+range. Shown with the other bettors in [[Kalshi paper bets]].

## Caveats

- Prices are Kalshi's best bid/ask at the end of each hour (the first minutes for hourly markets), not every tick, and assume our P$10 would fill at that price.
- Bets on one settle time share one price move: a single big day can make a rule look good.
- Paper only. A rule that passes still needs the demo-bot bar in [[Kalshi demo bot]] and Mikey's yes.

Related: [[Kalshi paper bets]] · [[Kalshi crypto markets]] · [[BTC and ETH forecaster]] · [[Forecast lab (Dec 2026)]] · [[Home]]
