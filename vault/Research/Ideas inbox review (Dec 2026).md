---
type: research
date: 2026-12-03
tags: [research]
---
# Ideas inbox review (Dec 2026)

The four ideas in the [[Ideas inbox]], each tested as an add-on to [[Twin Trend]] at several nearby settings. Decision: [[2026-12-03 Ideas inbox review]].

## How they were judged
- Period: 2019 onward ([[Out-of-sample test]]), [[Bitcoin|BTC]] and ETH, with each era's fees and slippage.
- The bar to change the bot ([[How the bot learns]]): [[Sharpe ratio|Sharpe]] at least 0.10 higher, worst drop no more than 5 points deeper, and still better with triple costs and when trading a day late ([[Stress test]], [[Execution delay]]).
- Extra checks: several nearby settings, and the 2019-22 and 2023-26 halves scored separately so one lucky stretch can't carry a result.
- Code: `bot/review_ideas.py`, full numbers in `results/idea_review.json`. Prices to 2026-12-02.

**Twin Trend (reference):** Sharpe 1.41 · +44%/yr · worst drop -37% · triple costs 1.16 · a day late 1.23 · halves 1.55 / 1.26

## 1. [[Faster exit in crashes]]: failed
| Variant | Sharpe | Per year | Worst drop | Triple costs | A day late | Halves |
|---|---|---|---|---|---|---|
| Trailing stop 10% below 20-day high | 1.29 | +38% | -35% | 0.98 | 1.18 | 1.44 / 1.11 |
| Trailing stop 15% | 1.39 | +43% | -38% | 1.11 | 1.22 | 1.55 / 1.21 |
| Trailing stop 20% | 1.37 | +43% | -37% | 1.11 | 1.27 | 1.49 / 1.25 |
| Trailing stop 25% | 1.42 | +45% | -37% | 1.16 | 1.23 | 1.55 / 1.26 |
| Out below the 20-day average | 1.28 | +36% | -29% | 0.93 | 1.12 | 1.65 / 0.86 |
| 10 days out after an 8% one-day fall | 1.40 | +42% | -36% | 1.12 | 1.21 | 1.57 / 1.21 |
| 10 days out after a 10% one-day fall | **1.47** | +46% | -35% | 1.21 | 1.25 | 1.66 / 1.25 |
| 10 days out after a 15% one-day fall | 1.42 | +44% | -37% | 1.16 | 1.23 | 1.56 / 1.26 |

- No variant cleared the bar. The best (sit out 10 days after a 10% one-day fall) added only 0.06 Sharpe, and the settings either side of it did nothing.
- Trailing stops were worse: they sold dips inside uptrends and bought back higher ([[Whipsaw]]).
- In 2022 itself Twin Trend lost 24%. The 20-day-average exit cut that to 18%, but cost far more in the 2023-26 recoveries (Sharpe 0.86 vs 1.26).
- Why: the 50-day filter is already the crash exit. A second, faster exit mostly adds trades.

## 2. [[Halving cycle as a filter]]: passed the bar, with caveats
Hold only part of Twin Trend's position from N days after each [[Halving history|halving]] until the next one.

| Variant | Sharpe | Per year | Worst drop | Triple costs | A day late | Halves | Clears bar? |
|---|---|---|---|---|---|---|---|
| 50% from day 450 | **1.52** | +33% | **-20%** | 1.28 | 1.36 | 1.83 / 1.14 | yes |
| 50% from day 540 | **1.52** | +35% | **-21%** | 1.28 | 1.35 | 1.82 / 1.15 | yes |
| 50% from day 630 | 1.46 | +34% | -27% | 1.21 | 1.30 | 1.72 / 1.13 | no (+0.05) |
| 50% from day 730 | 1.38 | +33% | -30% | 1.13 | 1.21 | 1.65 / 1.06 | no |
| 0% (fully out) from day 450 to 730 | 1.06 to 1.33 | +21 to +26% | -18 to -35% | | | | no |

**Every halving cycle, Twin Trend vs "50% from day 540"** (Sharpe · per year · worst drop):

| Cycle | Twin Trend | With the filter |
|---|---|---|
| 2013 to Jul 2016 | 2.83 · +147% · -28% | 2.84 · +116% · -24% |
| Jul 2016 to May 2020 | 2.23 · +84% · -29% | 2.45 · +73% · -17% |
| May 2020 to Apr 2024 | 1.65 · +58% · -37% | 1.89 · +53% · -21% |
| Apr 2024 to now | 0.86 · +20% · -24% | 0.86 · +17% · -18% |

- **What's consistent:** in all four cycles the filter cut the worst drop and kept Sharpe the same or better. Day 540 after the 2020 and 2024 halvings fell close to the Nov 2021 and Oct 2025 tops.
- **What it costs:** less return in every cycle, about 9 points a year since 2019 (+35% vs +44%). It trades return for a much smaller worst drop.
- **Why it isn't proven:**
  - There are only four halvings, and just two of them after 2019. This is the [[Lesson - Few independent cases|few independent cases]] problem.
  - The 2023-26 half was worse (1.15 vs 1.26), because the filter was half-out during the 2023 to early-2024 rally.
  - The result fades by day 630 to 730, so the timing has to be roughly right.
  - "Tops come 12 to 18 months after a halving" is widely known, so this window wasn't picked blind ([[Overfitting]]).

## 3. [[Paid on-chain data for MVRV]]: failed, and the data is free
The free [[Coin Metrics]] feed is back and current to 2026-12-02 (`bot/fetch_extra.py` refreshes it), so the paid-feed question is moot. MVRV was used one day late, as a live feed would be.

| Variant | Sharpe | Per year | Worst drop | Triple costs | A day late |
|---|---|---|---|---|---|
| Halve while [[MVRV ratio|MVRV]] > 2.0 | 1.32 | +34% | -30% | 1.05 | 1.16 |
| Halve while MVRV > 2.5 | 1.31 | +38% | -38% | 1.04 | 1.12 |
| Halve while MVRV > 3.0 | 1.37 | +42% | -37% | 1.11 | 1.18 |
| Halve while MVRV > 3.5 | 1.43 | +45% | -37% | 1.17 | 1.25 |
| Starter BTC position while MVRV < 0.8 / 1.0 / 1.2 | 1.42 to 1.43 | +45% | -36 to -37% | 1.16 to 1.17 | 1.23 to 1.28 |

- Trimming on "expensive" MVRV sold too early in bull runs. The 2024-25 top only reached MVRV of about 2.8, below the levels that marked earlier tops.
- Starter positions when "cheap" changed almost nothing. MVRV below 1 is rare and came during long bear markets, when the trend filter was already out.

## 4. [[Similar past markets as a vote]]: failed, and the analogs don't predict
Analogs were rebuilt for every day using only earlier days whose 30-day result was already known (walk-forward), with the same matching as [[Market now]].

Every variant scored the same as Twin Trend (Sharpe 1.41, worst drop -37%): the vote almost never fired. Strongly one-sided analogs are rare. More importantly, **they didn't predict the next month** (BTC, 2019 onward):

| Analogs said "higher in 30 days" | Days | Actually higher | Median next 30 days |
|---|---|---|---|
| 25 to 50% of the time | 955 | 66% | +5.0% |
| 50 to 75% of the time | 1,878 | 51% | +0.4% |
| 75 to 100% of the time | 30 | 33% | -2.3% |

- If anything the signal ran backwards: gloomy analogs came before better months. The "75%+" group is only 30 days, so read it as noise, not as a reverse signal.
- For [[Market now]]: today's BTC analog reading (67% higher) falls in the 50-75% group, which was a coin flip (51%). Treat the analog section as history, not a forecast. [[Signal stats]] warned about this.

## What this adds to the brain
- [[Lesson - Extra stops added little to a trend filter]]
- [[Lesson - Similar past days were a coin flip]]
- [[Lesson - Cycle timing cut drawdowns but cost return]]

Related: [[Strategy shootout (Dec 2026)]] · [[Team agents]] · [[Smarter agents]] · [[Lessons learned]]
