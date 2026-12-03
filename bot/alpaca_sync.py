"""Copy the real Alpaca paper bot's results (private repo Michael6741/twin-trend-live, log/runs.jsonl)
into data/alpaca.json for the website. Only account totals, weights and orders are copied: no keys,
no account ids.

Needs a read-only GitHub token for that repo in the TWIN_LIVE_TOKEN environment variable (a repository
secret on this site's repo). Without it this does nothing and the site shows the last copy.
Usage: python3 bot/alpaca_sync.py [path/to/runs.jsonl]   (a local file skips the download)
"""
import base64
import json
import os
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "alpaca.json"
KEEP = ("time_utc", "account", "trading_enabled", "close_day", "equity_usd", "gap", "orders")


def fetch():
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).read_text()
    tok = os.environ.get("TWIN_LIVE_TOKEN")
    if not tok:
        print("No TWIN_LIVE_TOKEN; keeping the last copy of the Alpaca results.")
        return None
    r = requests.get("https://api.github.com/repos/Michael6741/twin-trend-live/contents/log/runs.jsonl", timeout=20,
                     headers={"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json"})
    if r.status_code != 200:
        print(f"Could not read the Alpaca bot log ({r.status_code}); keeping the last copy.")
        return None
    return base64.b64decode(r.json()["content"]).decode()


def main():
    text = fetch()
    if text is None:
        return
    runs = [json.loads(l) for l in text.splitlines() if l.strip()]
    runs = [{k: r.get(k) for k in KEEP} for r in runs]
    orders = [dict(o, close_day=r["close_day"], time_utc=r["time_utc"]) for r in runs for o in (r.get("orders") or [])]
    daily = {}
    for r in runs:
        daily[r["close_day"]] = r["equity_usd"]                     # last equity seen for each daily close
    first = runs[0]["equity_usd"] if runs else None
    last = runs[-1] if runs else {}
    out = {"source": "Michael6741/twin-trend-live (Alpaca paper account, runs Twin Trend)",
           "runs": len(runs), "first_run": runs[0]["time_utc"] if runs else None, "last_run": last.get("time_utc"),
           "account": last.get("account"), "trading_enabled": last.get("trading_enabled"),
           "start_equity": first, "equity": last.get("equity_usd"),
           "return": (last["equity_usd"] / first - 1) if runs and first else None,
           "daily": [[d, v] for d, v in sorted(daily.items())], "orders": orders[-30:], "order_count": len(orders)}
    OUT.write_text(json.dumps(out, indent=1))
    print(f"Alpaca: {len(runs)} runs, equity {out['equity']}, {len(orders)} orders")


if __name__ == "__main__":
    main()
