---
type: research
date: 2026-12-04
tags: [research, stocks, crypto, simulation, overfitting]
code: bot/simlab.py
results: results/simlab.json
---
# Simulation lab (Dec 2026)

**Question:** real history is only one path. If we run our rules through thousands of *possible* histories, including economies that never happened, which ones still work?
**Short answer:** very few rules hold up everywhere, and the ones that do are the boring, slow ones. On stocks, a new rule, [[Jobs + trend + crash brake (stock agent)|Jobs + trend + crash brake]], survived the simulations and then beat both the market and [[Jobs + trend]] on risk in real 1990-2026 data it never saw, but it still made less per year than holding the S&P 500 since 2011. On crypto, nothing beat [[Twin Trend]]: it ranked near the top of 2,149 rules in simulated worlds too, which is good news for the real bot. The biggest lesson is about overfitting: picking the best rule on real history alone was almost useless for predicting the future; picking on simulations worked far better.

Code: `bot/simlab.py` (re-run with `python bot/simlab.py`, about 20 minutes). Every rule's numbers: `results/simlab_variants.csv`.

## What was simulated
Each market gets two kinds of worlds, 400 histories each (1,600 in total):

| World | Stocks (30 years each) | Crypto (12 years each) |
|---|---|---|
| **Reshuffled history** | Real months from 1948-1989 (prices, T-bill rate, change in unemployment) cut into chunks of about a year and glued together in random order | Real [[Bitcoin]] days from 2012-2018 in chunks of about two months, with growth toned down to ~40%/yr |
| **Made-up economies** | An economy that moves between expansion, overheating, scares, recessions, crashes, recoveries and stagflation, with unemployment and interest rates moving along. Six flavors: normal, crash-heavy, inflation-heavy, calm, lost decade, and fast crashes with late jobs data | Accumulation, bull runs, blow-off tops, crashes and sideways years, plus flash crashes. Five flavors: normal, fading bubbles, choppy, giant bubbles, long winter |

Only the *design* years feed the simulators, so the real test years (stocks 1990-2026, crypto 2019-2026) stay unseen. Ether in the simulations is a stand-in: Bitcoin with more kick plus its own wandering trend.

How realistic? Holding the market in the reshuffled stock worlds made a median 12.1%/yr with a -37% worst drop (real 1949-89: 12.5%, -48%). The made-up economies are deliberately harsher: 9.3%/yr, -55% median worst drop, and 41% of them had a drop over 60%. Crypto worlds are brutal: holding Bitcoin fell more than 60% in essentially every one, as it did in real life.

## What was tested: 4,423 rules, about 3.5 million backtests
- **Stocks (2,274 rules):** buy and hold at 1x-2x, trend switches (with and without a buffer band), moving-average crossovers, momentum, volatility targeting, [[Jobs + trend]] (80 settings, up to 2x), a Sahm-style jobs-only rule, buy-the-dip leverage, four new rules (below) and **2,000 randomly built rules** (1-3 conditions from price trend, volatility, distance from the high, jobs and interest rates, joined by AND, OR or majority, at 1x-2x).
- **Crypto (2,149 rules):** moving-average filters, crossovers, momentum, Donchian breakouts, volatility targeting, 48 Twin Trend variants, BTC-only trend + risk budget, five new rules and **2,000 random rules**.

**The bar to count as robust** (simulations only): beat buy-and-hold on return per unit of risk ([[Sharpe ratio]]) in at least 55% of histories in **both** worlds, with a smaller median worst drop in both, and not losing on median Sharpe in any flavor of economy. Survivors were then checked once on real out-of-sample years with normal costs, triple costs and trading a day late.

## New rules invented here
| Rule | Idea | Robust? |
|---|---|---|
| **Jobs + trend + crash brake** (stocks) | [[Jobs + trend]], plus a fast exit when the market falls 8-10% in four weeks with volatility above 30% (the March 2020 kind of crash that monthly jobs data is too slow for). Back in above the 50-day average | **12 of 24 settings** |
| **Two of three alarms** (stocks) | Step out only when two of three alarms ring: price below its average, unemployment rising, volatility high | **20 of 36**, the most robust family |
| Calm leverage (stocks) | 1.5-2x only when the market is rising and calm | 0 of 18 |
| Jobs-gated volatility target (stocks) | Size by volatility up to 2x, out only when trend and jobs both look bad | 0 of 12 |
| **Twin Trend + bubble brake** (crypto) | Twin Trend on a 100-day trend, half size while Bitcoin is over 3x its 200-day average | **9 of 9** |
| Trend ladder (crypto) | A quarter of the account per moving average Bitcoin is above | 9 of 9, but fell over 60% in most made-up worlds |
| Bubble brake, crash cool-off, slow-and-fast agreement (crypto) | BTC-only trend rules with a brake for blow-off tops, a sit-out after deep crashes, or two speeds agreeing | robust vs holding, far behind Twin Trend |

## Stocks: results
| Rule | Reshuffled: per year / worst drop / beats market on risk | Made-up: per year / worst drop / beats market on risk | Real 1990-2026: per year / Sharpe / worst drop |
|---|---|---|---|
| Hold the market | 12.1% / -37% / | 9.3% / -55% / | 11.0% / 0.52 / -55% |
| [[Jobs + trend]] (250-day, 12-month jobs) | 12.4% / -32% / 86% | 10.0% / -36% / 71% | 11.6% / 0.63 / -34% |
| **Jobs + trend + crash brake** | 12.4% / -30% / **88%** | 10.3% / -34% / **74%** | **11.3% / 0.67 / -27%** |
| **Two of three alarms** | 12.2% / -24% / 87% | 10.8% / -29% / **78%** | 10.6% / **0.68** / **-22%** |
| Hold 1.5x (leverage) | 13.5% / -55% / 0% | 8.9% / -76% / 0% | |

- **Crash brake** is the only new rule that cleared every real-data check: higher return, higher Sharpe and a smaller worst drop than the market, and better than Jobs + trend on Sharpe and worst drop, even with triple costs (Sharpe 0.64) or trading a day late (0.68). By decade: 1990s 16.4% (market 17.8%), 2000s **5.1%** (-0.4%), 2010s 11.4% (13.6%), 2020-26 **13.0%** (15.2%, Jobs + trend 10.8%). The brake did its job in 2020, which is where Jobs + trend got hurt.
- **Two of three alarms** was the most robust rule in the simulations and had the smallest drops in real data, but made less than the market (10.6% vs 11.0%).
- In the stock agents' own walk-forward test (self-tuned each quarter, real ETF prices, 2011-2026): S&P 500 13.7%/yr, Sharpe 0.84, worst drop -34%; **crash brake 11.6%, 0.85, -24%**; two of three alarms 10.8%, 0.84, -19%; Jobs + trend 11.7%, 0.76, -34%. So the same Sharpe as the market with a third less drop, but about 2 points a year less return in a long bull market. Insurance, again ([[Lesson - Trend rules buy smaller drops, not more return]]).
- **Leverage broke in bad economies.** Of 1,512 settings that could go above 1x, only 2 passed (Two of three alarms at 1.5x). Holding 1.5x had a median worst drop of -76% in made-up economies; Jobs + trend at 1.5x beat the market on risk in only 56% of reshuffled histories, with deeper drops, and failed in harsher worlds ([[Lesson - Leverage breaks in bad economies]]).
- Only 135 of 2,000 random stock rules (7%) were robust.

## Crypto: results (real test 2019-2026)
| Rule | Simulations: beats holding BTC on risk (reshuffled / made-up) | Fell over 60% (made-up) | Real: per year / Sharpe / worst drop |
|---|---|---|---|
| Hold BTC | | 100% | 39.9% / 0.86 / -77% |
| **[[Twin Trend]]** (the real bot) | 100% / 98% | 14% | 44.3% / **1.41** / -37% |
| Twin Trend + bubble brake | 99% / 99% | 5% | 36.0% / 1.21 / **-34%** |
| Twin Trend, bigger risk budget (100%) | 100% / 99% | **70%** | **65.0%** / 1.32 / -50% |
| Moving-average filter, 100-day | 87% / 80% | 87% | 53.0% / 1.19 / -39% |
| Moving-average filter, 20-day | 99% / **49%** (fails) | 93% | |
| Donchian 100/20 (was 20/10) | 76% / 68% (20/10: 94% / 51%) | 47% (20/10: 79%) | 30.2% / 0.96 / -42% (20/10: 31.8% / 0.92 / -58%) |

- **Every one of the 48 Twin Trend variants was robust**, and the most robust single-coin rule was far behind. What makes Twin Trend strong is two coins plus a risk budget (volatility sizing), not any one signal ([[Lesson - Two coins and a risk budget beat any one signal]]). Caveat: Ether in the simulations is a stand-in.
- **Nothing beat Twin Trend.** No rule beat it on Sharpe *and* worst drop in most histories of both worlds, and none passed the bar on real 2019-2026 data. A slower 100-day Twin Trend beat it in 74% of made-up economies but only 13% of reshuffled histories: no clear answer, so no change.
- **Fast rules are fragile.** The fast settings the shootout picked (20-day average, 14-day momentum, Donchian 20/10) beat holding in reshuffled history but failed in made-up economies; slower settings (100-day average, 60-day momentum, Donchian 100/20) passed both ([[Lesson - Slow trend rules survive more worlds]]).
- 865 of 2,000 random crypto rules (43%) beat holding Bitcoin on risk: in crypto almost any sensible trend rule beats holding, which is why the bar must be Twin Trend, not Bitcoin.

## Overfitting, measured
The classic mistake is to try many rules on the real past and keep the best. Here is what that would have done:

| Pick the top 10 rules by... | Stocks: Sharpe when picked → in 1990-2026 | Crypto: Sharpe when picked → in 2019-2026 |
|---|---|---|
| ...their record in real design years | 1.22 → **0.18** (4.1%/yr, worse than the market's 0.52) | 2.80 → 1.13 (33%/yr) |
| ...their record across the simulations | 0.80 → **0.59** (9.6%/yr) | 2.32 → 1.20 (47%/yr) |

How well a rule's ranking predicted its real out-of-sample ranking (rank correlation, 2,000 random rules): **real design years 0.04, simulations 0.60** in stocks, and 0.08 vs 0.60 in crypto. In other words, a great record on one real history told us almost nothing; doing well across many possible histories told us a lot. See [[Lesson - One history is one roll of the dice]] and [[Overfitting]].

## What changed (paper only)
- New stock agents (family "Simulation-tested"): [[Jobs + trend + crash brake (stock agent)|Jobs + trend + crash brake]] and [[Two of three alarms (stock agent)|Two of three alarms]]. They are **on trial**: the champion review skips them, so the Alpaca stock account can't switch to them unless the owner says yes.
- New crypto agents: [[Twin Trend + bubble brake agent|Twin Trend + bubble brake]] (the safest) and [[Twin Trend, bigger risk budget agent|Twin Trend, bigger risk budget]] (the aggressive one).
- [[Donchian breakout agent|Donchian breakout]] upgraded from 20/10 to 100/20 days: fragile in simulations before, and better on real 2019-2026 data after (Sharpe 0.96 vs 0.92, worst drop -42% vs -58%). Other fast agents were left alone because their slower versions did worse on real 2019-2026 data, and evidence was mixed.
- [[Twin Trend]], the real bot and the Alpaca accounts are unchanged. Review: [[2026-12-04 Simulation lab review]].

## Limits
- Simulations are only as good as their recipes. Reshuffling keeps real day-to-day behaviour but breaks long cycles (like the Bitcoin halving cycle), and made-up economies reflect my guesses about how economies behave.
- Stocks were simulated as one index with T-bills; bonds, gold and single stocks were not.
- Ether is a stand-in in the crypto simulations, which flatters two-coin rules if the real link between Bitcoin and Ether changes.
