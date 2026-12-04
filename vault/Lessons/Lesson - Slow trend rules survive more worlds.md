---
type: lesson
tags: [lesson, crypto, stocks, trend, simulation]
---
# Lesson - Slow trend rules survive more worlds

In the [[Simulation lab (Dec 2026)]] the fast crypto settings picked in the [[Strategy shootout (Dec 2026)]] (a 20-day average, 14-day momentum, a 20/10-day [[Donchian breakout agent|Donchian breakout]]) did well in reshuffled real history but failed in made-up economies: they won only about half the time against holding [[Bitcoin]]. Slower versions (100-day average, 60-day momentum, Donchian 100/20) passed in both. On stocks the same: 200-300 day averages survived, 50-100 day ones didn't.

Fast rules fit the rhythm of the particular past they were tuned on; slow rules only need markets to trend at all, which every world we built did. Fees also eat fast rules ([[Lesson - Fees eat fast trading]]).

Caveat: on real 2019-2026 data the fast settings were not always worse (14-day momentum beat 60-day before stress tests), so only the Donchian agent was switched.

Evidence: `results/simlab_variants.csv` · Related: [[Lesson - Trend following works in crypto]] · All lessons: [[Lessons learned]]
