---
type: "market"
tags: [market]
---
# Volatility history

How wild the market was (30-day volatility, yearly), and what happened over the next 30 and 90 days. "Up after 30d" is the share of days that were higher 30 days later.

### BTC
| When | Days | Next 30d (median) | Up after 30d | Next 90d (median) | Bad case 30d (worst 10%) |
|---|---|---|---|---|---|
| under 40% | 1,133 | +6% | 65% | +25% | -18% |
| 40-60% | 1,807 | +2% | 55% | +10% | -18% |
| 60-80% | 1,227 | +1% | 53% | +4% | -18% |
| 80-120% | 1,068 | +8% | 63% | +22% | -17% |
| over 120% | 717 | -5% | 44% | +5% | -35% |

### ETH
| When | Days | Next 30d (median) | Up after 30d | Next 90d (median) | Bad case 30d (worst 10%) |
|---|---|---|---|---|---|
| under 40% | 173 | -1% | 45% | +21% | -23% |
| 40-60% | 767 | -0% | 49% | +11% | -25% |
| 60-80% | 1,134 | +1% | 53% | -3% | -25% |
| 80-120% | 1,255 | +3% | 55% | +10% | -25% |
| over 120% | 775 | +8% | 58% | +31% | -32% |

## Lessons
- For [[Bitcoin|BTC]], calm markets (under 40%) were followed by a higher month 65% of the time (median +6%); very wild ones (over 120%) only 44% of the time, with a bad case of -35% in 30 days.
- That supports how [[Twin Trend]] uses volatility: it holds more when calm and shrinks its position when markets get wild (40% risk budget), rather than trying to predict direction from it.
- BTC volatility now: 83% a year, higher than 72% of past days.

Concepts: [[Volatility]] · [[Volatility targeting]] · [[Position sizing]] · [[Lesson - Calm markets were better to hold]]

---
Built by `bot/market.py` from daily closes in `data/history/`. Context for reviews, not a trading rule. See [[How the bot learns]].
