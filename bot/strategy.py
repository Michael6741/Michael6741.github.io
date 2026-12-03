"""THE strategy the bot trades: "Twin Trend".

Rules (decided once a day at the 00:00 UTC daily close):
  1. Trend filter  - hold a coin (BTC, ETH) only while its price is above its 50-day average.
  2. Risk budget   - size each coin so it contributes ~40%/yr volatility (calm market -> up to
                     full allocation, wild market -> smaller). Never uses leverage.
  3. Strength tilt - if ETH has been beating BTC (ETH/BTC above its 50-day average), shift the
                     split to 75/25 toward ETH; otherwise 75/25 toward BTC.
  4. Fee guard     - only trade when the target portfolio moved by more than 10% in total.
Anything not invested sits in cash (USD / a stablecoin).
"""
import strategies as S

PARAMS = dict(syms=("BTC", "ETH"), lengths=(50,), target_vol=0.4, rel_tilt=True, band=0.10)


def target_weights(close, vol=None):
    return S.ensemble(close, vol, **PARAMS)
