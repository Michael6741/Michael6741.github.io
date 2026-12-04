---
type: research
updated: "2026-12-04 03:29 UTC"
beat_twin_trend: 0
tags: [research, agent, team]
---
# Team agents

Eight newer agents (Dec 2026). Four combine the original 20 agents instead of reading the market themselves, and four use data the originals never had. Each runs its own $10,000 paper account like the others.

- **[[Team vote agent|Team vote]]**: each month follows the 8 agents with the best [[Sharpe ratio]] over the past year, weighted by that Sharpe.
- **[[Market mood switch agent|Market mood switch]]**: labels each day bull, bear or sideways ([[Market regime]]: [[Bitcoin|BTC]] above or below a rising or falling 200-day average). Each January it learns which 3 agents did best in each mood, using earlier years only.
- **[[Majority vote agent|Majority vote]]**: one agent, one vote. Holds a coin only while at least 70% of the trend and volatility agents hold it, sized to 40% [[Volatility]]. Added after the [[Beat the S&P 500 study (Dec 2026)]] found that picking last year's best agents (the Team vote) did worse than counting everyone's vote equally.
- **[[Stablecoin liquidity trend agent|Stablecoin liquidity trend]]**: trend following, but only while the dollars parked in stablecoins are growing (new money waiting to buy crypto).
- **[[Conviction sizing agent|Conviction sizing]]**: the more of the 7 trend agents agree, the bigger the position ([[Position sizing]]), sized to 40% [[Volatility]].
- **[[Funding-rate guard agent|Funding-rate guard]]**: trend following that steps aside when [[Funding rates]] are in the top 10% of the past year.
- **[[Fear & Greed contrarian agent|Fear & Greed contrarian]]** and **[[Fear & Greed trend agent|Fear & Greed trend]]**: use the [[Fear and Greed index]].

## Did they beat Twin Trend? (no)
Tested on 2019 onwards without peeking ([[Walk-forward test]], [[Out-of-sample test]]), then with triple costs and trading a day late ([[Stress test]], [[Execution delay]]). The rule to replace [[Twin Trend]]: Sharpe at least 0.10 higher, worst drop no more than 5 points deeper, and still better in both stress tests.

| Agent | Sharpe | Per year | Worst drop | Triple costs | A day late | Beats Twin Trend? |
|---|---|---|---|---|---|---|
| [[Twin Trend]] | 1.41 | +44% | -37% | 1.16 | 1.23 | |
| [[Team vote agent\|Team vote]] | 0.95 (Twin 1.41) | +30% | -45% | 0.75 | 0.87 | no |
| Team vote + Twin Trend | 1.02 (Twin 1.41) | +32% | -43% | 0.82 | 0.93 | no |
| [[Market mood switch agent\|Market mood switch]] | 1.03 (Twin 1.41) | +34% | -49% | 0.81 | 0.94 | no |
| [[Majority vote agent\|Majority vote]] | 1.11 (Twin 1.41) | +16% | -23% | 0.82 | 0.99 | no |
| [[Stablecoin liquidity trend agent\|Stablecoin liquidity trend]] | 1.16 (Twin 1.41) | +47% | -42% | 1.03 | 1.10 | no |
| [[Conviction sizing agent\|Conviction sizing]] | 1.18 (Twin 1.41) | +31% | -35% | 0.89 | 1.09 | no |
| [[Funding-rate guard agent\|Funding-rate guard]] (from 2020-04) | 1.14 (Twin 1.36) | +42% | -58% | 0.91 | 1.21 | no |
| [[Fear & Greed contrarian agent\|Fear & Greed contrarian]] | 0.40 (Twin 1.41) | +8% | -69% | 0.40 | 0.44 | no |
| [[Fear & Greed trend agent\|Fear & Greed trend]] | 1.08 (Twin 1.41) | +41% | -58% | 0.92 | 1.04 | no |
| Twin Trend + funding guard (from 2020-04) | 1.22 (Twin 1.36) | +33% | -37% | 0.88 | 1.06 | no |
| Twin Trend + greed guard | 1.25 (Twin 1.41) | +36% | -37% | 0.98 | 1.08 | no |
| Twin Trend + conviction | 1.44 (Twin 1.41) | +41% | -32% | 1.16 | 1.22 | no |

Rows marked "from" start when their data starts, and are compared with Twin Trend over the same dates. Variants that add a signal to Twin Trend itself were checked too; none is switched on unless it passes.

Nothing passed, so the real bot stays on Twin Trend. See [[Lesson - Combining agents did not beat Twin Trend]].

## Daily vs 4-hour decisions ([[Trading costs]])
| Rule | Daily | 4-hour | 4-hour fast | Trades a year (daily / 4h / fast) |
|---|---|---|---|---|
| Moving-average filter (20 days) | 0.78 | 1.02 | 0.12 | 40 / 78 / 198 |
| Moving-average filter (50 days) | 1.27 | 1.25 | 0.64 | 19 / 42 / 108 |
| Time-series momentum (14 days) | 1.14 | 0.85 | 0.03 | 44 / 104 / 222 |
| Donchian breakout (20/10 days) | 0.93 | 0.90 | 0.74 | 17 / 16 / 65 |
| MACD (12/26/9) | 0.86 | 0.85 | 0.51 | 27 / 26 / 114 |

**Verdict:** 4-hour decisions helped 1 of 5 rules (Moving-average filter (20 days)). The bot keeps its once-a-day decision.

## Data sources (downloaded on GitHub's servers)
- fear_greed: 3225 days, 2018-02-01 to 2026-12-04
- funding_deribit_BTC-PERPETUAL: 2776 days, 2019-04-30 to 2026-12-04
- funding_deribit_ETH-PERPETUAL: 2776 days, 2019-04-30 to 2026-12-04
- funding_kraken_BTC: 367 days, 2025-12-03 to 2026-12-04
- funding_kraken_ETH: 367 days, 2025-12-03 to 2026-12-04
- binance_BTC: not reachable (HTTPSConnectionPool(host='fapi.binance.com', port=443): Read timed out. (read ti)
- binance_ETH: not reachable (HTTPSConnectionPool(host='fapi.binance.com', port=443): Read timed out. (read ti)
- coinmetrics_CapMVRVCur: 5983 days, 2010-07-18 to 2026-12-03
- coinmetrics_AdrActCnt: 6000 days, 2010-07-01 to 2026-12-03
- coinmetrics_HashRate: 6000 days, 2010-07-01 to 2026-12-03
- coinmetrics_FlowInExUSD: 5703 days, 2011-04-24 to 2026-12-03
- coinmetrics_FlowOutExUSD: 5703 days, 2011-04-24 to 2026-12-03
- coinmetrics_SplyExNtv: 5703 days, 2011-04-24 to 2026-12-03
- coinbase_BTC: not reachable (HTTPSConnectionPool(host='api.exchange.coinbase.com', port=443): Read timed out.)
- coinbase_ETH: not reachable (HTTPSConnectionPool(host='api.exchange.coinbase.com', port=443): Read timed out.)

Related: [[Smarter agents]] · [[Trade database]] · [[Agent leaderboard]] · [[How the bot learns]]
