---
type: research
date: 2026-12-09
tags: [research, kalshi, polymarket, prediction-markets, paper]
---
# Prediction markets study (Dec 2026)

**Question (Mikey, 2026-12-09):** "do extensive research and analysis of tracking Kalshi and prediction markets. Gather as much data as you need and form strategies."

**Short answer:** prices on Kalshi are mostly right, and the way they are wrong is the well-known one: **long shots are overpriced and favourites are slightly underpriced.** Buying cheap contracts (under 15¢) lost 30-70% of the money in every category we looked at. Buying heavy favourites (85-99¢) roughly breaks even, and in a few places it made a small, steady profit after fees: about **1-5% per bet**. Eight such rules passed our tests and now bet on paper ([[Prediction-market paper bets]]). Nothing else passed: no momentum rule, no "fade the move" rule, no long-shot rule, and nothing on Polymarket that we could trust (its history isn't a price you could really buy at). These are tiny edges with a nasty shape (win 2¢ most days, lose 95¢ now and then), so they are **paper only**.

Related: [[Kalshi betting simulation]] (the same question for Bitcoin/Ether, nothing passed) · [[Kalshi crypto markets]] · [[Brier score]] · [[Calibration]] · [[Prediction market]] · [[2026-12-09 Prediction markets review]]

## What a prediction market is, in one paragraph
A contract pays $1 if something happens ("Will New York's high be above 45°F on Tuesday?") and $0 if not. Its price, say 30¢, is the crowd's chance (30%). **Kalshi** is a US exchange regulated by the CFTC; **Polymarket** is a crypto-based one. You buy from other people, so to profit you must be right more often than the price says, by more than the fees. Kalshi's fee is 7% × price × (1 − price) per contract (biggest at 50¢: 1.75¢), and some series also charge resting orders a quarter of that. Polymarket started charging takers in 2026 (up to 5% × p × (1 − p) by category; makers pay nothing).

## What the research papers say
- **Bürgi, Deng & Whelan, "Makers and Takers: The Economics of the Kalshi Prediction Market"** (UCD/GWU working paper, 2025-26; 300,000+ Kalshi prices 2021-2025). Contracts under 10¢ lose over 60% of their money; the average contract loses about 20% before fees. People who pay the asking price ("takers") lost about 31%; people whose resting orders got filled ("makers") lost about 10-12%. Makers buying at 50¢+ made about +2%. The bias is in every category, strongest in crypto, and was weaker in 2025. [paper](https://www.ucd.ie/economics/t4media/WP2025_19.pdf)
- **Jon Becker's analysis of Kalshi trades** (2025): long shots return about 43¢ per dollar, worse than a slot machine; the money flows from long-shot buyers to whoever sells to them.
- **Le, "Decomposing Crowd Wisdom"** (arXiv 2602.19520, 2026; 292 million trades on Kalshi and Polymarket): prices are well calibrated within an hour of the end; further out they are *under-confident* (a 70¢ contract a month out is closer to 75%). Weather markets are over-confident at short range.
- **Moshrefi, "Systematic Bias in Sports Prediction Markets"** (arXiv 2607.14430, 2026; 23 million Kalshi sports trades): game prices are well calibrated until the last ten minutes; parlays are overpriced.
- **Qin & Yang, "Polymarket-v1 Database"** (arXiv 2606.04217, 2026; 1.2 billion Polymarket trades): on Polymarket the bias runs the other way and is tiny (cheap tokens lose ~0.3¢, 80-90¢ tokens gain ~1¢). The top 1% of market makers handle 84% of the making.
- **Saguillo et al., "Arbitrage in Prediction Markets"** (arXiv 2508.03474, AFT 2025): about $40 million of "can't lose" profit was taken on Polymarket when linked prices didn't add up to $1, almost all by fast bots.

## The data we gathered (all public, read only, no account)
- **Kalshi, 36,359 settled markets in 6,124 events, May 2022 to Dec 2026**, in nine categories: commodities 9,488 (gold, silver, oil, gas, copper daily/weekly), weather 6,031 (daily highs and rain in eight cities), sports 5,870 (NFL, NBA, college football and basketball, tennis), culture 5,511 (YouTube views, award nominations, "will X say Y" mention markets), economics 2,905 (gas and diesel prices, mortgage rates, Texas power demand), finance 2,757 (S&P 500, Nasdaq, Treasury yields), politics 2,301 (Nov 2026 midterms, state races, Trump approval, shipping-lane closures), tech 969 (AI model rankings and market shares), crypto 527 (other coins; Bitcoin/Ether were done in the [[Kalshi betting simulation]]). The 84 busiest series of the last 45 days, top 8 per category, up to 100 events each from Kalshi's live data and 100 from its archive.
- For each market: Kalshi's real best bid and ask, last trade and volume at 1, 2, 3, 6, 12, 24, 48, 72 and 168 hours before it was due to be decided (every hour of the last 72 for sports games), plus the lowest and highest trade in the hour after (to tell whether a resting order would have been filled).
- **Polymarket, 15,273 resolved markets in 1,877 events** (Jan 2024 to Dec 2026: sports 11,548, politics 1,625, crypto 1,238, geopolitics 436, others), with its hourly price history. Polymarket only keeps one price per hour, not the bid and ask, so its results can't prove a tradable edge.
- Code: `bot/pm_kalshi.py` and `bot/pm_poly.py` (download, run by `.github/workflows/pm-data.yml`; Kalshi only answers from Mikey's PC), `bot/pm_study.py` (the study). Data in `data/pm/`; numbers in `results/pm_study.json` and `results/pm_study.md`.

## How rules were tested (the honest version)
- Every market is one $10 bet at one moment, using only prices known then.
- **Taker** bets pay Kalshi's real ask (or 1 − bid for NO) plus the fee. **Maker** bets rest at the bid and only count if a trade went *through* our price in the next hour, so we also get the bad fills (you mostly get filled when the price is about to go against you).
- Hours are counted back from the time a market was **scheduled** to be decided, never from when it actually closed (a game that ends early would otherwise leak the answer), and no price from after a market closed is used.
- Older 65% of days pick rules ("train"); the newest 35% judge them ("test", Kalshi from 4 Feb 2026).
- **To pass**, a rule must make money on its own in **both** halves with a 95% confidence band above zero (resampling whole days, because markets decided the same day move together), still make money with **fees doubled**, and have 150+ test bets on 30+ days. Only Kalshi rules can pass (real bid/ask). 5,208 rules tried (category × side × price band × hours before × taker/maker, plus "follow the last move" and "fade the last move").

## A bug we caught (worth remembering)
The first run said buying long shots in sports, commodities and Polymarket World Cup markets returned **+30% to +80%**. Too good, so it was a bug: to save downloads we kept the *busiest* strikes of each ladder (point spreads, price ranges, exact scores), but the strikes near the final answer are the ones that get busy, so the sample quietly favoured long shots that came true. After re-downloading with every market (or a random few), the "edge" vanished. [[Lesson - Picking the busiest strikes peeks at the answer]].

## Results
### 1. Are Kalshi's prices right? (all categories, every look-back time)
| Price | Happened |
|---|---|
| 0-2¢ (avg 1.5¢) | 0.5% |
| 2-5¢ (3.2¢) | 1.3% |
| 5-10¢ (7.1¢) | 4.3% |
| 10-20¢ (14.9¢) | 13.3% |
| 20-30¢ | 24.2% at 24.8¢ |
| 40-50¢ | 46.9% at 44.7¢ |
| 50-60¢ | 52.9% at 55.0¢ |
| 80-90¢ (84.5¢) | 86.4% |
| 90-95¢ (92.6¢) | 95.1% |
| 95-98¢ (96.5¢) | 97.8% |
| 98-100¢ (98.4¢) | 99.5% |

So a 3¢ contract happens about 1.3% of the time: you pay more than double the fair price. A 93¢ contract happens 95% of the time: a little cheap.

### 2. What every bet would have returned (taker, after fees)
- Buying YES at 1-5¢: **−73%**. At 5-15¢: **−44%**. At 15-30¢: −13%. 30-85¢: −2% to −7%.
- Buying at 85-99¢ (either side): about **0% to +0.7%**. Resting orders on favourites: about −2% to +0.3%; resting orders on long shots still lost 30-60%.
- How good the prices are (Brier score, lower is better; 0.25 = coin flip), one day before: tech 0.035, crypto 0.054, economics 0.056, politics 0.082, finance 0.083, culture 0.111, commodities 0.122, weather 0.123, sports 0.171.

### 3. The rules that passed (8 of 5,208 tried)
All eight buy the **favourite**:
| Rule | Test bets | Test return | 95% band low | Fees ×2 | Train return |
|---|---|---|---|---|---|
| Commodities: buy NO at 85-95¢, 1 hour before, pay the ask | 242 on 98 days | **+5.1%** | +3.3% | +4.5% | +7.3% (41 bets) |
| Commodities: either side at 85-95¢, 1 hour before, pay the ask | 474 | +2.9% | +0.9% | +2.4% | +7.3% |
| Weather: buy NO at 95-99¢, 1 day before, resting order | 397 on 148 days | +1.9% | +0.8% | +1.9% | +3.1% |
| Weather: either side at 95-99¢, 1 day before, resting order | 404 | +2.0% | +0.7% | +2.0% | +3.1% |
| All categories: NO at 95-99¢, 1 day before, resting order | 556 | +1.5% | +0.3% | +1.5% | +3.2% |
| All categories: either side at 95-99¢, 1 day before, resting order | 643 | +1.3% | +0.1% | +1.3% | +3.2% |
| Culture: buy NO at 95-99¢, 6-12 hours before, pay the ask | 422 on 90 days | +1.1% | +0.6% | +0.9% | +1.5% |
| Culture: either side at 95-99¢, 6-12 hours before, pay the ask | 675 | +1.2% | +0.9% | +1.1% | +1.5% |

**Why to be careful:** 5,208 rules were tried, and these overlap (the "either side" and "NO" versions share most bets), so think of it as about four ideas, not eight. Train halves were small (41-91 bets). They win 95-99% of the time for 1-5¢ each and lose 85-99¢ when wrong, so one bad week can erase months; e.g. weather NO at 96.6¢ won 98.5% of 397 bets. Profits are about **2-20¢ per $10 bet**. And we don't know how many contracts were really on offer at those prices, so a real account might get much less. Resting-order fills are estimated, not known.

### 4. Things that did NOT work
- **Long shots** anywhere (Kalshi or Polymarket), as taker or maker.
- **Late momentum** ("follow the last 5-10¢ move") and **fading** moves: nothing passed.
- **Polymarket**: after the bug fix, one Polymarket rule would pass if its history were tradable: in sports, buying the *second* listed outcome (often the home team or the Under) when it costs 50-70¢, 2-3 days before (+20% on 1,769 newer bets, +5% on older ones). That is too good to believe from one-price-per-hour data on thin side-markets, so instead of trusting it we now check it live at Polymarket's real asks.
- **Cross-venue gaps (Kalshi vs Polymarket)**: we could line up only 11 games in the history (team codes and times differ between the venues), too few to say anything. The 2025 arbitrage paper shows real gaps exist, but bots close them in seconds and the fees on both sides (about 3¢ combined near 50¢) eat most of them.
- **Market making** (resting orders on both sides): the fill check shows the problem: resting orders get filled mostly when the price is about to move against them. Only the favourite side survived.

## What now bets on paper
`bot/pm_bets.py` runs hourly in the bot (on the PC) and writes [[Prediction-market paper bets]] and the "Every Kalshi category" section of predict.html. It bets P$10 on every Kalshi market that matches a passed rule (from `data/pm/rules.json`), settles from Kalshi's own result, and handles resting orders honestly (filled only if trades go through our price within the hour, otherwise cancelled). It also runs one **Polymarket check**: P$10 on the second outcome of sports markets when its **real** order-book ask is 50-70¢, 2-3 days before, to see live whether that Polymarket result survives real prices. No account, no keys, no orders.

**Bar before anything beyond paper:** 300+ settled bets over 30+ days, still profitable after fees, then Mikey decides. Kalshi trading (even demo) also needs the bar in [[Kalshi demo bot]].

## Re-running
`python bot/pm_study.py` (minutes; uses `data/pm/`). New data: `pm-data.yml` runs daily (Kalshi top-up on the PC, Polymarket on GitHub).
