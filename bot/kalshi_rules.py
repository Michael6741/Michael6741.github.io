"""Betting rules for Kalshi's Bitcoin/Ether markets, shared by the simulation (bot/kalshi_sim.py) and the live
paper bettors (bot/kalshi_bets.py), so a rule bets the same way in both.

A rule is a small dict. `decide()` says, for one market at one moment (or for numpy arrays of many), whether
the rule buys YES (+1), buys NO (-1) or sits out (0). Inputs:
  p      the forecaster's chance of YES (bot/forecaster.py), may be nan
  bid    Kalshi's best YES bid, ask: best YES ask (buying NO costs 1 - bid)
  hours  hours until the market settles
  kind   "above", "below" or "range"
  ret1, ret4: the coin's move over the last 1 and 4 hours (0.01 = +1%)

Families:
  model     bet when the chance (forecaster, or forecaster blended with Kalshi's price) beats the price by `edge`
  longshot  no model: buy NO on cheap YES contracts (or YES on expensive ones), the "favourite-longshot" idea
  momentum  no model: after a move of `move` over `look` hours, buy YES (follow) or NO (fade) on "above" markets
            near 50/50 (for "below" markets the sides flip)
Every rule also has: horizon (min, max hours), price band for what we pay, kinds it bets on, sides allowed.
"""
from __future__ import annotations

import numpy as np

FEE = 0.07
MAX_SPREAD = 0.06


def fee_per(price):
    return FEE * price * (1 - price)


def label(r):
    h = f"{r['hmin']:g}-{r['hmax']:g}h" if r["hmax"] < 1e6 else f"{r['hmin']:g}h+"
    kinds = "+".join(r["kinds"])
    side = {"both": "", "yes": ", YES only", "no": ", NO only"}[r["side"]]
    band = f", pays {r['lo'] * 100:.0f}-{r['hi'] * 100:.0f}¢"
    if r["family"] == "model":
        src = "forecaster" if r.get("blend", 0) == 0 else f"forecaster {100 - r['blend'] * 100:.0f}% + Kalshi {r['blend'] * 100:.0f}%"
        return f"{src}, edge {r['edge'] * 100:.0f}¢, {h}, {kinds}{band}{side}"
    if r["family"] == "longshot":
        return f"buy {'NO' if r['dir'] == 'no' else 'YES'} when YES costs {r['plo'] * 100:.0f}-{r['phi'] * 100:.0f}¢, {h}, {kinds}"
    return (f"{'follow' if r['dir'] == 'follow' else 'fade'} a {r['move'] * 100:.1f}% move over {r['look']}h, {h}, "
            f"{kinds}{band}")


def decide(r, p, bid, ask, hours, kind, ret1, ret4):
    p, bid, ask, hours = (np.asarray(x, dtype=float) for x in (p, bid, ask, hours))
    kind = np.asarray(kind)
    no_ask = 1 - bid
    ok = (ask - bid <= MAX_SPREAD) & (bid > 0) & (ask < 1) & (hours >= r["hmin"]) & (hours < r["hmax"]) & \
        np.isin(kind, r["kinds"])
    yes = np.zeros(ok.shape, bool)
    no = np.zeros(ok.shape, bool)
    if r["family"] == "model":
        q = p if r.get("blend", 0) == 0 else (1 - r["blend"]) * p + r["blend"] * (bid + ask) / 2
        q = np.where(np.isnan(q), 0.5, q)
        valid = ~np.isnan(p)
        yes = valid & (q - ask - fee_per(ask) >= r["edge"])
        no = valid & ((1 - q) - no_ask - fee_per(no_ask) >= r["edge"])
    elif r["family"] == "longshot":
        band = (ask >= r["plo"]) & (ask <= r["phi"])
        if r["dir"] == "no":
            no = band
        else:
            yes = band
    elif r["family"] == "momentum":
        ret = np.asarray(ret1 if r["look"] == 1 else ret4, dtype=float)
        up, down = ret >= r["move"], ret <= -r["move"]
        mid = (bid + ask) / 2
        near = np.abs(mid - 0.5) <= 0.3
        flip = np.where(kind == "below", -1, 1)
        want = np.where(up, 1, np.where(down, -1, 0)) * flip * (1 if r["dir"] == "follow" else -1)
        want = np.where(near & (kind != "range"), want, 0)
        yes, no = want > 0, want < 0
    if r["side"] == "yes":
        no = np.zeros(ok.shape, bool)
    elif r["side"] == "no":
        yes = np.zeros(ok.shape, bool)
    yes &= ok & (ask >= r["lo"]) & (ask <= r["hi"])
    no &= ok & (no_ask >= r["lo"]) & (no_ask <= r["hi"]) & ~yes
    return np.where(yes, 1, np.where(no, -1, 0))


def grid():
    """Every rule the simulation tries."""
    rules = []
    H = [(0, 2), (2, 12), (12, 30), (30, 1e9), (0, 1e9)]
    K = [["above", "below"], ["range"], ["above", "below", "range"]]
    for hmin, hmax in H:
        for kinds in K:
            for edge in (0.02, 0.04, 0.06, 0.10, 0.15):
                for lo, hi in ((0.05, 0.95), (0.15, 0.85), (0.30, 0.70)):
                    for side in ("both", "yes", "no"):
                        for blend in (0.0, 0.5):
                            rules.append(dict(family="model", hmin=hmin, hmax=hmax, kinds=kinds, edge=edge, lo=lo, hi=hi,
                                              side=side, blend=blend))
            for plo, phi in ((0.02, 0.10), (0.05, 0.15), (0.10, 0.25), (0.75, 0.90), (0.85, 0.95)):
                for d in ("no", "yes"):
                    rules.append(dict(family="longshot", hmin=hmin, hmax=hmax, kinds=kinds, plo=plo, phi=phi, dir=d,
                                      lo=0.0, hi=1.0, side="both"))
        for move in (0.005, 0.01, 0.02):
            for look in (1, 4):
                for d in ("follow", "fade"):
                    rules.append(dict(family="momentum", hmin=hmin, hmax=hmax, kinds=["above", "below"], move=move,
                                      look=look, dir=d, lo=0.05, hi=0.95, side="both"))
    for i, r in enumerate(rules):
        r["id"] = i
    return rules
