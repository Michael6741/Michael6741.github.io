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

## Interim check (2026-12-16 06:30 UTC, 105 days: Sep 1 – Dec 16, about 9,960 windows per coin)
With more than twice the data, the lead from round 3 faded:
- **Grid:** BTC 18 passed vs 18 by luck; ETH 7 vs 12. That's pure luck.
- **Learning bot, favourites only:** BTC −0.34% per bet (36% of settings in profit), ETH −0.24% (43%).
  - That's down from +1.1% and +0.5% on 45 days.
  - It's still a bit better than the fair game (−0.44% and −0.93%), but no longer profitable.
- **Learning bot, free to pick any rule:** loses 10–17% per bet. Chasing last week's winners is the worst way to "adapt".

*Round 4 (all the history Kalshi has) is added below when the download finishes.*

Related: [[Lesson - Long shots lose, favourites barely break even]] · [[Lesson - Kalshi's 15-minute prices beat our model]] · [[Lesson - A limit order fills when you are wrong]]
