---
type: research
date: 2026-12-16
status: in progress
tags: [research, kalshi, bitcoin, ether, 15-minute, campaign]
---
# Kalshi research campaign (Dec 2026)

**Ask (Mikey, 2026-12-16):** "do hours of research and simulation based on the kalshi trading … thousands of simulations and try different strategies and log findings in vault". Paper only, read-only public data, nothing runs on the Mac.

This note collects the campaign's results. Earlier rounds: [[Kalshi 15-minute simulations (Dec 2026)]] (344 rules) and [[Kalshi 15-minute paper-trade research (Dec 2026)]] (228 trading styles).

## Round 3 (45 days of 15-minute data, Oct 31 – Dec 16)
Code: `bot/kalshi15_campaign.py`, `bot/kalshi15_campaign2.py`, `bot/kalshi_campaign_hourly.py`. Numbers: `results/kalshi15_campaign*.json`, `results/kalshi_hourly_campaign.json`.

### 1. Big rule grid: 5,488 rules
- **Grid:** 14 price bands × 14 minutes × 14 filters per coin. The filters are time of day, calm/wild market, weekday/weekend, the previous window's result, and distance from the line.
- **Passes vs luck:**
  - BTC: 5 passed, while 7 pass by luck alone (fair-game copy).
  - ETH: 6 passed, while 4 pass by luck.
- **Overall:** no better than luck.
- **Every pass is the same idea:** buy the side priced 93–99.5¢ at minutes 9–12. Lesson: [[Lesson - Near-copies of a rule are one piece of evidence]].

### 2. Replaying the learning bot week by week: 1,080 settings
- **How it works:** each week the bot looks back 1–4 weeks, picks its best 1–10 rules by a score, and trades them only the NEXT week, so nothing it trades was used to choose it. This is the honest test of "adapt over time".
- **Settings:** lookback, number of rules, score (profit / per bet / cautious), minimum bets, and which rules it may choose from.

| Rules the bot may choose from | BTC median return (share of settings in profit) | ETH | Same in the fair game (BTC / ETH) |
|---|---|---|---|
| All 2,744 rules | −5.8% (31%) | −30.5% (2%) | +0.3% / −12.1% |
| Only unfiltered rules | −9.8% (29%) | −20.3% (3%) | −1.9% / −8.0% |
| **Only favourites (80¢+)** | **+1.1% (69%)** | **+0.5% (57%)** | −0.6% / −0.5% |

- **Freedom hurts:** a bot that may pick from everything chases last week's lucky rules and loses badly.
- **Favourites only is the one thing that beat the fair game on both coins,** by about 1–1.5¢ per P$10 bet. It's small and comes from only 7 weeks, so it's a lead to watch, not proof.
- The best single settings showed +15% to +28% returns, but they're the best of 540 tries each, so they mean nothing on their own.

### 3. Calibration map (how often each price really wins)
- Of about 580 price/minute cells per coin, only 8 (BTC) and 6 (ETH) were profitable after fees in both halves.
- ETH's are all the 98–100¢ side late in the window (+0.2% to +1% per bet).
- BTC also had NO at 64–66¢ in minutes 1–3 winning 69–75% of the time instead of 65%. That's likely the falling market (BTC $59k → $45k) rather than a lasting pattern.

### 4. Cross-coin signals: 528 rules
- **Question:** if Kalshi already rates ETH strongly over or under its line, does BTC follow more often than BTC's own price says (and vice versa)?
- **Result: 0 passed (0 by luck).** Only 22–23% of these rules made money in the test half. Kalshi's traders already price the link between the two coins.

### 5. Power check: 4,800 simulated markets with a planted edge
I planted a known edge in a copy of the real data and counted how often our test finds it:

| Rule | 1¢ edge | 2¢ | 3¢ | 5¢ |
|---|---|---|---|---|
| 92–97¢ at minute 12 (BTC / ETH) | 11% / 7% | 31% / 28% | 75% / 67% | 100% / 100% |
| 97–99.5¢ at minute 11 | 47% / 45% | 91% / 91% | 100% | 100% |
| 75–85¢ at minute 8 | 1% / 1% | 7% / 3% | 18% / 16% | 53% / 46% |
| 45–55¢ at minute 5 (coin-flip prices) | 1% / 1% | 2% / 1% | 7% / 1% | 19% / 15% |

What this tells us:
- For late favourites, a 3¢+ edge would almost surely have shown up. Since it didn't, any real edge there is under about 2¢ per contract.
- For coin-flip prices, 45 days is far too little: even a 5¢ edge would be missed 4 times in 5. "Nothing passed" there means "we can't tell", not "there's nothing".
- So more data matters. The campaign is downloading all the older 15-minute history Kalshi has, to re-run everything.

### 6. Hourly, daily and weekly "above $X" markets: 784 rules + 1,080 bot settings
- **Data:** 34,000 betting chances, Oct 9 – Dec 15.
- **Grid:** BTC 0 passed (luck 0); ETH 1 passed (luck 1).
- **Learning bot:** median −0.6% (BTC) / −0.7% (ETH), with 42% of settings in profit, vs the fair game at −7.1% / −3.1%.
- **Calibration, for 1-hour markets:**

| Price you pay for YES | BTC won | ROI after fee | ETH won | ROI |
|---|---|---|---|---|
| 2–10¢ (avg 4.3¢) | 2.8% | −50% | 2.4% | −57% |
| 10–30¢ | 15.6% | −21% | 15.2% | −26% |
| 30–50¢ | 35.5% | −14% | 35.3% | −14% |
| 50–70¢ | 57.8% | −6% | 58.3% | −5% |
| 70–90¢ | 80.1% | −2% | 81.6% | +0.4% |
| 90–98¢ | 93.6% | −1% | 93.7% | −0.6% |

This is the classic **favourite–longshot bias**: the cheaper the contract, the worse the deal. Kalshi's hourly data keeps only strikes near where the price settled, which flatters long shots. So the real long-shot losses are, if anything, bigger.

## So far
1. Kalshi's crypto prices are close to fair. Every way of picking bets that has freedom to roam loses after fees.
2. The one consistent lead across rounds: **buying the strong favourite (80–99¢), especially late in a 15-minute window, roughly breaks even to +1%.** The learning loop ([[Kalshi 15-minute learning log]]) now only needs to answer whether that survives new data.
3. Long shots are the worst bet on Kalshi at every horizon.

## Interim check (2026-12-16 06:30 UTC, 105 days): withdrawn
> **Wrong, see Round 4.** Every price before Oct 16 had been saved 100× too small, so this check mixed 45 days of broken data in. Its "the lead faded" conclusion is not valid.

With more than twice the data, the lead from round 3 faded:
- **Grid:** BTC 18 passed vs 18 by luck; ETH 7 vs 12. That's pure luck.
- **Learning bot, favourites only:** BTC −0.34% per bet (36% of settings in profit), ETH −0.24% (43%).
  - That's down from +1.1% and +0.5% on 45 days.
  - It's still a bit better than the fair game (−0.44% and −0.93%), but no longer profitable.
- **Learning bot, free to pick any rule:** loses 10–17% per bet. Chasing last week's winners is the worst way to "adapt".

## Round 4: all the history Kalshi has (2026-12-16, 280 days)
**Data:** every 15-minute window from Mar 11 to Dec 16, 2026: about 26,450 windows per coin, minute by minute.

### First, a bug
Kalshi serves windows before Oct 16 from an "archive" that writes prices in dollars where the newer feed writes cents. Our downloader divided them by 100 again, so every older price looked like 0–1¢. Rules simply never fired on that data, which is why the 105-day interim check looked like the lead was fading. The downloader now spots and fixes this (`fix_scale` in `bot/kalshi15_history.py`), and `--repair` re-scaled the 41,312 saved windows. After the fix, old and new months price the same way (a 90¢ favourite at minute 14 wins about 99% in both).

### 1. The big grid: 2,744 rules per coin, 60/40 time split
- **BTC: 29 passed, but 54 would pass by luck. ETH: 16 passed vs 20 by luck.** Nothing beats chance.

### 2. The original 344 rules (`kalshi15_sim.py`)
- BTC 2 passed (luck 0.6): favourites 92–97¢ at minute 5 (+1.1% / +2.0%), 97–99¢ at minute 7 (+0.5% / +1.2%).
- ETH 1 passed (luck 0.8): 97–99¢ at minute 11 (+0.3% / +0.4%).
- Kalshi's price still beats our volatility model at every minute (Brier at minute 13: 0.064 vs 0.077 BTC).

### 3. Learning bot (540 settings, re-learns every week)
| | BTC | fair game | ETH | fair game |
|---|---|---|---|---|
| Free to pick any rule | −9.7% | −4.5% | −17.6% | −21.2% |
| Favourites (80¢+) only | **−0.04%** | −0.07% | **+0.08%** | −0.42% |
| Share of favourite settings in profit | 44% | 43% | 57% | 13% |

Favourites-only is break-even. Chasing whatever won last week loses badly, again.

### 4. Where favourites do best: by minute
Buying the favourite, P$10 at the ask with the fee, every minute of 280 days:
- **60–90¢ favourites lose 0.8–3.5% at every minute.** The fee eats them.
- **90–99.5¢ favourites in minutes 4–10 mostly make +0.1% to +0.8%** on both coins.
- **The same favourites at minutes 12–14 lose up to 1.7%.** Our live seed rule "92–97¢ at minute 12" sits there (about −0.5% on both coins), so the learning loop should retire it as live picks pile up. The other seed, "97–99.5¢ at minute 11", is slightly positive (+0.4%) and passed the test on ETH.

One bet per window, first chance in the minute range:

| Rule | Bets | ROI | First 60% / last 40% | 95% range |
|---|---|---|---|---|
| BTC 92¢+ at minutes 4–10 | 11,543 | +0.27% | +0.23% / +0.32% | −0.14% to +0.68% |
| ETH 92¢+ at minutes 4–10 | 12,205 | +0.45% | +0.45% / +0.44% | +0.04% to +0.83% |
| ETH 95¢+ at minutes 5–9 | 6,541 | +0.60% | +0.84% / +0.25% | +0.16% to +1.02% |

That's the best lead in four rounds. It's also tiny: +0.45% on P$10 is about 4.5¢ a bet, and it's the best of 8 slices I looked at, so part of it is selection. BTC's range includes zero.

### 5. Cross-coin and power
- Cross-coin: 0 of 264 passed on each coin (luck 0).
- With 280 days, a 2¢ edge on 92–97¢ favourites at minute 12 would be caught 93–94% of the time, and a 1¢ edge on 97–99.5¢ 97–98% of the time. So the late-favourite edge is now ruled out above ~1–2¢.
- Coin-flip prices (45–55¢) are still hard: a 5¢ edge is caught 70% of the time, 3¢ only 12–20%.

### 6. Round-2 strategies again (228 rules: selling early, limit orders, following price moves)
- **0 passed on either coin (0 by luck).** Selling early −8%, limit orders −28% (they fill when you're wrong), following/fading Kalshi's price moves −5% to −6.5%.
- Late favourite by time and mood: everything within ±0.5%. Slightly better at night/Asia hours (+0.2%), on weekends (+0.15% / +0.36%) and in wild markets (+0.25%); slightly worse in US evening hours. All of these are within noise.
- Bankroll check (P$10 a bet, test months): "97–99.5¢ at minute 11" had a losing month 26% (BTC) / 14% (ETH) of the time, worst drawdown about P$20.

### Round 4 verdict
1. Kalshi's 15-minute crypto prices are fair to within about 1¢. With 280 days, nothing beats luck.
2. **The only thing near profit is buying a 90¢+ favourite in the middle of the window (minutes 4–10): +0.3% to +0.6% a bet, below the noise for BTC and just above it for ETH.** At P$10 that's a few cents a bet.
3. Favourites at minutes 12–14 are slightly negative, mid-range favourites and long shots lose.
4. Next: the paper learning loop now has 280 days to re-test against. I'd add "92¢+ favourite at minutes 4–10" as a paper candidate and let the forward test (300+ bets) decide. No real-money step is close.



Related: [[Lesson - Check the units of downloaded data]] · [[Lesson - Long shots lose, favourites barely break even]] · [[Lesson - Kalshi's 15-minute prices beat our model]] · [[Lesson - A limit order fills when you are wrong]]
