---
type: "market"
tags: [market]
---
# Signal stats

For every day in history: what the market looked like, and what happened over the next 30 and 90 days. This is the raw material for testing ideas. Over all days, [[Bitcoin|BTC]] was higher 30 days later 57% of the time, so a signal is only interesting if it moves that number a lot.

Read with care: neighbouring days overlap (day 1 and day 2 share 29 of their next 30 days), so the real number of independent cases is about 30 times smaller than "Days". A pattern here is a lead to test, not a rule.

## BTC
### Distance from the 50-day average (Twin Trend's signal)
| When | Days | Next 30d (median) | Up after 30d | Next 90d (median) | Bad case 30d (worst 10%) |
|---|---|---|---|---|---|
| 20%+ below | 346 | -1% | 47% | +5% | -36% |
| 10-20% below | 692 | -0% | 49% | +4% | -24% |
| 0-10% below | 1,481 | +3% | 57% | +6% | -23% |
| 0-10% above | 1,571 | +3% | 55% | +15% | -18% |
| 10-20% above | 817 | +4% | 60% | +19% | -17% |
| 20%+ above | 997 | +11% | 64% | +37% | -18% |

### 90-day change (momentum)
| When | Days | Next 30d (median) | Up after 30d | Next 90d (median) | Bad case 30d (worst 10%) |
|---|---|---|---|---|---|
| down 30%+ | 630 | +3% | 56% | +4% | -20% |
| down 0-30% | 1,636 | +2% | 57% | +6% | -21% |
| up 0-30% | 1,408 | +3% | 56% | +19% | -19% |
| up 30-100% | 1,306 | +3% | 56% | +12% | -15% |
| up 100%+ | 883 | +9% | 58% | +27% | -25% |

### Drop from the all-time high
| When | Days | Next 30d (median) | Up after 30d | Next 90d (median) | Bad case 30d (worst 10%) |
|---|---|---|---|---|---|
| 75%+ below | 753 | +5% | 65% | +34% | -17% |
| 50-75% below | 1,985 | +2% | 54% | +7% | -21% |
| 30-50% below | 1,385 | +1% | 53% | +9% | -21% |
| 10-30% below | 908 | +6% | 61% | +30% | -21% |
| within 10% | 922 | +4% | 57% | +11% | -16% |

## ETH
### Distance from the 50-day average (Twin Trend's signal)
| When | Days | Next 30d (median) | Up after 30d | Next 90d (median) | Bad case 30d (worst 10%) |
|---|---|---|---|---|---|
| 20%+ below | 406 | +8% | 63% | +15% | -29% |
| 10-20% below | 593 | -3% | 43% | +4% | -26% |
| 0-10% below | 897 | -1% | 48% | -4% | -29% |
| 0-10% above | 779 | +5% | 58% | +11% | -22% |
| 10-20% above | 524 | +7% | 61% | +18% | -19% |
| 20%+ above | 858 | +3% | 55% | +19% | -28% |

### 90-day change (momentum)
| When | Days | Next 30d (median) | Up after 30d | Next 90d (median) | Bad case 30d (worst 10%) |
|---|---|---|---|---|---|
| down 30%+ | 668 | +3% | 56% | +1% | -30% |
| down 0-30% | 1,033 | -1% | 48% | +11% | -25% |
| up 0-30% | 817 | +0% | 50% | +2% | -24% |
| up 30-100% | 945 | +2% | 54% | +10% | -23% |
| up 100%+ | 553 | +24% | 68% | +31% | -29% |

### Drop from the all-time high
| When | Days | Next 30d (median) | Up after 30d | Next 90d (median) | Bad case 30d (worst 10%) |
|---|---|---|---|---|---|
| 75%+ below | 773 | +6% | 60% | +15% | -29% |
| 50-75% below | 1,356 | +4% | 57% | +19% | -22% |
| 30-50% below | 1,004 | -1% | 47% | -0% | -30% |
| 10-30% below | 583 | -5% | 43% | -2% | -27% |
| within 10% | 390 | +10% | 60% | +16% | -26% |

## What the numbers say (BTC)
- Trend shows up: above its 50-day average, BTC was higher 30 days later 59% of the time (median next 90 days +21%); below it, 54% (median next 90 days +5%). The gap is modest for any one month. Twin Trend's edge comes mostly from being out of the market during long bears, not from calling the next month.
- 20% or more below the average, the bad case for the next 30 days was -36%. That's the zone Twin Trend sits out.
- Days 75%+ below the all-time high were followed by strong 90-day gains (median +34%), but nearly all of them come from four bear-market bottoms, so it's four cases, not 753. Buying dips failed every test in the [[Strategy shootout (Dec 2026)]].

Concepts: [[50-day moving average]] · [[Momentum]] · [[Mean reversion]] · [[Trend following]] · [[Lesson - Few independent cases]] · [[Lesson - Buying dips failed]] · [[Backtesting]]

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
