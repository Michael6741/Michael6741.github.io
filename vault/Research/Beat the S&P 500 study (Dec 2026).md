---
type: research
date: 2026-12-04
tags: [research, stocks, crypto, benchmark]
code: bot/beat_spy.py
results: results/beat_spy.json
---
# Beat the S&P 500 study (Dec 2026)

**Question:** with more data, can any rule beat simply holding the S&P 500, honestly, after costs?
**Short answer:** one stock rule passed every test ([[Jobs + trend]]), but its whole edge came from the two recession crashes of 2000-2009 and it **lagged the S&P 500 over the last ten years**. Adding a small [[Bitcoin]] slice to the S&P 500 beat it since 2019, but that rests on Bitcoin's huge run and may not repeat. Nothing here is a sure thing; the S&P 500 stays the stock champion.

Code: `bot/beat_spy.py` (re-run with `python bot/beat_spy.py`). Data: `bot/fetch_research.py`.

## New data (all free, in `data/extra/research/`)
- **Ken French data library**: daily US market return and T-bill rate since 1926, plus portfolios of momentum stocks, profitable companies, small and large companies and 10 industries. These are built from company fundamentals, so they stand in for a fundamentals database (SEC company facts would need a contact address on every request).
- **FRED (St. Louis Fed)**: unemployment, jobless claims, yield curve, corporate-bond spreads, VIX, financial conditions, Fed balance sheet, money supply, recessions, full history.
- **Shiller**: monthly S&P 500 price, dividends, earnings and CAPE since 1871.
- **Yahoo**: ^GSPC since 1927, VIX, and the funds a strategy would actually buy (SSO/UPRO 2x/3x, MTUM, QUAL, USMV, VLUE, RSP, IBIT...).
- **DefiLlama**: total stablecoin supply since 2017 (dollars parked in crypto).

## The bar
Judged only on years the settings were **not** picked on (stocks: picked 1927-1989, tested 1990-2026; crypto: picked before 2019, tested 2019-2026). To "beat the S&P 500" a rule needs: higher return, higher [[Sharpe ratio]], a worst drop no deeper than the market's, still higher return with triple costs and trading a day late, 60%+ of nearby settings also winning ([[Parameter sensitivity]]), and a [[Luck test]] p under 0.10.

## Stocks, 1990-2026 (market: 11.0%/yr, Sharpe 0.52, worst drop -55%)
| Rule | Picked setting | Per year | Sharpe | Worst drop | Tests passed |
|---|---|---|---|---|---|
| [[Jobs + trend]], risk-matched (about 1.5x) | 250-day avg, 1-year jobs avg | **13.9%** | **0.58** | -48% | **7/7** |
| [[Jobs + trend]] | 250-day avg, 1-year jobs avg | 11.6% | **0.63** | **-34%** | **7/7** |
| Profitable companies (top 30%) | no timing | 12.5% | 0.61 | -45% | 5/7 (no luck test possible) |
| Leveraged buy and hold 1.5x | | 12.4% | 0.47 | -75% | 4/7 |
| Credit stress + trend | | 9.7% | 0.55 | -43% | 3/7 |
| Momentum stocks (top 20%) + trend | | 9.2% | 0.46 | -42% | 2/7 |
| Trend switch (price only) | 100-day avg | 7.2% | 0.44 | -42% | 1/7 |
| Leveraged trend (price only) | 1.25x, 100-day | 7.2% | 0.38 | -52% | 1/7 |

The 2x model was checked against the real SSO fund over 2010-2026: 21.4%/yr modelled vs 21.9% real, same worst drop.

### Why Jobs + trend works, and its catch
Price-only trend rules sell in every scary dip and buy back higher (see [[Lesson - Trend rules buy smaller drops, not more return]]). Adding one question, *is unemployment rising?*, means the rule only leaves the market when a falling price comes with a weakening economy, i.e. a likely recession. Out about 12% of the time since 1990.

By decade (risk-matched version vs market): 1990s 20.9% vs 17.8%, 2000s **6.2% vs -0.4%**, 2010s 16.8% vs 13.6%, 2020-26 11.7% vs 15.2%. The 2020 crash was too fast for monthly jobs data, so it rode it down. In the stock agents' own walk-forward test (2016-2026, self-tuned each quarter) Jobs + trend made 11.3%/yr and the 1.5x version 14.5% against the S&P 500's 14.4%, with a deeper worst drop. It insures against recessions; it does not beat a bull market.

Caveat: FRED gives today's revised unemployment numbers, not the first-published ones; revisions are small, and a 40-day delay is used so the rule never sees a number before it was published.

### Reality check on factor funds
The paper "profitable companies" and momentum edges did not show up in the real funds: since 2013 MTUM made 14.4%/yr vs SPY 14.1%, QUAL 13.3% vs 13.6%, USMV 11.8% vs 14.7%, SPLV 10.1% vs 13.6%. See [[Lesson - Factor funds didn't beat the index lately]].

## Crypto with stocks, 2019-2026 (S&P 500: 16.4%/yr, Sharpe 0.74, worst drop -34%)
| Rule | Picked | Per year | Sharpe | Worst drop |
|---|---|---|---|---|
| S&P 500 + 15% Bitcoin, no timing | | 22.2% | 0.92 | -33% |
| S&P 500 + 15% Bitcoin while above its 200-day avg | | 20.5% | 0.93 | -32% |
| ... while the Fed's balance sheet grows | | 18.0% | 0.87 | -32% |
| ... while stablecoin supply grows | | 17.9% | 0.82 | -33% |

All four passed their checks, but this is a bet on Bitcoin, not a proven edge: Bitcoin rose more than 10x in the test years. The trend version keeps most of the gain and steps aside in Bitcoin crashes. See [[Lesson - Bitcoin's edge for stocks is a bet, not a proof]].

## Crypto agents: how they vote
The old [[Team vote agent|Team vote]] backs last year's 8 best agents. Tested 2019-2026 it made 30%/yr with a -45% worst drop (Sharpe 0.95). Counting every trend and volatility agent's vote equally and holding only when 70% agree (settings picked on 2015-2018) gave Sharpe 1.11 and a -23% worst drop, but 16%/yr. Skipping near-duplicate agents when picking winners made things worse (Sharpe 0.53-0.88). Nothing beat [[Twin Trend]] (Sharpe 1.41). A stablecoin-supply filter on a 50-day trend cut the worst drop from -58% to -42% but also cut return. See [[Lesson - Picking last year's best agents backfired]].

## What changed (paper only)
- Stock agents: [[Jobs + trend]] and Jobs + trend 1.5x (holds half SPY, half SSO when in), and S&P 500 + Bitcoin trend slice (research only: never champion, because the stock trader can't buy Bitcoin). They join the quarterly champion review like every other agent.
- Crypto agents: [[Majority vote agent|Majority vote]] and [[Stablecoin liquidity trend agent|Stablecoin liquidity trend]].
- The hourly crypto agent run takes about a third of the time: each agent's backtest runs once and is shared by its summaries, and the vote counter no longer loops day by day.
- [[Twin Trend]] and the real bot are unchanged. Review: [[2026-12-04 Beat the S&P 500 review]].
