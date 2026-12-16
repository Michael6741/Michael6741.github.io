"""Kalshi's 15-minute BTC/ETH numbers for the public website, refreshed every minute. Read only.

Browsers can't read Kalshi (it refuses requests that come from a website), so this runs on a GitHub server
(kalshi-live.yml) and keeps publishing Kalshi's current 15-minute markets as one small file:

    branch "kalshi-live" -> live15.json
    read by the site at https://raw.githubusercontent.com/Michael6741/Michael6741.github.io/kalshi-live/live15.json

The branch holds a single commit that is replaced each minute (force-pushed), so it never grows and never
touches main or GitHub Pages. Same shape as data/kalshi/live15.json (bot/kalshi15.py), which stays the fallback.

  python bot/kalshi15_live.py --minutes 350 --every 60    # what the workflow runs
  python bot/kalshi15_live.py --once --no-push            # one fetch, print, no git
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kalshi15 as K  # noqa: E402

BRANCH = "kalshi-live"
FILE = "live15.json"
SETTLED_EVERY = 300   # seconds between refreshes of the settled-results list (it changes every 15 min)


def git(*args, inp=None):
    return subprocess.run(["git", *args], input=inp, capture_output=True, text=True, check=True).stdout.strip()


def publish(body):
    """Replace the kalshi-live branch with one commit holding live15.json."""
    blob = git("hash-object", "-w", "--stdin", inp=body)
    tree = git("mktree", inp=f"100644 blob {blob}\t{FILE}\n")
    commit = git("commit-tree", tree, "-m", "Kalshi 15-minute live numbers (replaced every minute)")
    git("push", "-q", "-f", "origin", f"{commit}:refs/heads/{BRANCH}")


def snapshot(settled_cache):
    now = datetime.now(timezone.utc)
    out = {"updated": now.isoformat(timespec="seconds"), "source": "Kalshi public API, refreshed every minute",
           "coins": {}}
    refresh = time.time() - settled_cache.get("_t", 0) > SETTLED_EVERY
    for coin, series in K.SERIES.items():
        opened = sorted((K.window(coin, m) for m in K.markets(series, "open", 5)), key=lambda w: w["close"] or "")
        if refresh or coin not in settled_cache:
            st = [K.window(coin, m) for m in K.markets(series, "settled", 100)]
            settled_cache[coin] = sorted((w for w in st if w["result"] in ("yes", "no") and w["target"] and w["final"]),
                                         key=lambda w: w["close"] or "")[-96:]
        out["coins"][coin] = {"series": series, "open": opened[:1], "settled": settled_cache[coin]}
    if refresh:
        settled_cache["_t"] = time.time()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--minutes", type=float, default=350, help="how long to keep going")
    ap.add_argument("--every", type=float, default=60, help="seconds between refreshes")
    ap.add_argument("--once", action="store_true")
    ap.add_argument("--no-push", action="store_true")
    a = ap.parse_args()
    end = time.time() + a.minutes * 60
    cache, fails = {}, 0
    while True:
        t0 = time.time()
        try:
            body = json.dumps(snapshot(cache), separators=(",", ":"))
            if a.no_push:
                print(body[:600])
            else:
                publish(body)
            fails = 0
        except (requests.RequestException, subprocess.CalledProcessError, ValueError) as e:
            fails += 1
            print(f"{datetime.now(timezone.utc):%H:%M:%S} failed ({fails}): {e}", flush=True)
            if fails >= 30:
                return 1
        if a.once or time.time() + a.every > end:
            return 0
        time.sleep(max(1, a.every - (time.time() - t0)))


if __name__ == "__main__":
    sys.exit(main())
