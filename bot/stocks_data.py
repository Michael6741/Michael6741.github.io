"""Stock price history for the stock agents.

Builds and maintains data/stocks/closes.parquet: one column per ticker, one row per trading day
since 2005, split- and dividend-adjusted closes (Yahoo Finance). The universe is every stock that was
in the S&P 500 at any point since 2005 (point-in-time list from github.com/fja05680/sp500, so
companies that later left or went bust are included where free data exists) plus a set of ETFs.

    python3 bot/stocks_data.py --full     # first build, ~5 minutes
    python3 bot/stocks_data.py            # daily top-up: last month of prices for live tickers
"""
import argparse, io, sys, time, concurrent.futures as cf
from pathlib import Path
import numpy as np, pandas as pd, requests

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data" / "stocks"
CLOSES = OUT / "closes.parquet"          # only written by a --full rebuild (rename it to closes_base)
BASE = OUT / "closes_base.parquet"
RECENT = OUT / "recent_returns.csv"
MEMBERS = OUT / "sp500_members.parquet"
SP500_URL = ("https://raw.githubusercontent.com/fja05680/sp500/master/"
             "S%26P%20500%20Historical%20Components%20%26%20Changes%20(Updated).csv")
YAHOO = "https://query1.finance.yahoo.com/v8/finance/chart/{}"
UA = {"User-Agent": "Mozilla/5.0"}
START = "2005-01-01"
# ETFs: the market, bonds, gold, cash (BIL = T-bills) and the 9 original sector funds
ETFS = ["SPY", "QQQ", "IWM", "EFA", "EEM", "AGG", "IEF", "TLT", "SHY", "GLD", "BIL", "VNQ", "DBC",
        "XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY",
        "SSO"]   # 2x S&P 500 fund, used by the risk-matched "Jobs + trend" agent (history before it is modelled)


def membership(refresh=False):
    """Monthly table of S&P 500 members: index = month-end, value = list of tickers."""
    if MEMBERS.exists() and not refresh:
        m = pd.read_parquet(MEMBERS)
        return m.set_index("date")["tickers"].str.split(",")
    r = requests.get(SP500_URL, headers=UA, timeout=60); r.raise_for_status()
    df = pd.read_csv(io.StringIO(r.text), parse_dates=["date"]).set_index("date").sort_index()
    df = df[df.index >= pd.Timestamp(START) - pd.Timedelta(days=40)]
    # keep the list in force at the end of each month (and the latest one)
    keep = df.groupby(df.index.to_period("M")).tail(1)
    keep = keep["tickers"].apply(lambda s: ",".join(sorted(set(s.split(",")))))
    out = keep.rename("tickers").reset_index()
    OUT.mkdir(parents=True, exist_ok=True)
    if not (MEMBERS.exists() and pd.read_parquet(MEMBERS).equals(out)):
        out.to_parquet(MEMBERS, index=False)
    return out.set_index("date")["tickers"].str.split(",")


def yahoo(t, start=None, rng=None):
    params = {"interval": "1d", "events": "div,splits"}
    if rng: params["range"] = rng
    else: params.update(period1=int(pd.Timestamp(start).timestamp()), period2=int(time.time()))
    err = None
    for attempt in range(4):
        try:
            r = requests.get(YAHOO.format(t.replace(".", "-")), headers=UA, timeout=30, params=params)
            if r.status_code == 404: return t, None
            if r.status_code == 429: time.sleep(5 * (attempt + 1)); continue
            r.raise_for_status()
            res = r.json()["chart"]["result"]
            if not res or "timestamp" not in res[0]: return t, None
            res = res[0]
            adj = res["indicators"].get("adjclose", [{}])[0].get("adjclose") or res["indicators"]["quote"][0]["close"]
            s = pd.Series(adj, index=pd.to_datetime(res["timestamp"], unit="s").normalize(), dtype="float64")
            s = s.dropna(); s = s[~s.index.duplicated(keep="last")]
            return t, s
        except Exception as e:
            err = e; time.sleep(2 * (attempt + 1))
    print("failed", t, err, file=sys.stderr)
    return t, None


def clean(s):
    """Drop obviously broken prints: zero/negative prices and one-day spikes that fully reverse."""
    s = s[s > 0]
    r = s.pct_change()
    spike = (r.abs() > 0.6) & (r.shift(-1).abs() > 0.4) & (np.sign(r) != np.sign(r.shift(-1)))
    return s[~spike]


def full_build(workers=8):
    m = membership(refresh=True)
    tickers = sorted({t for ts in m for t in ts} | set(ETFS))
    print(len(tickers), "tickers")
    cols = {}
    with cf.ThreadPoolExecutor(workers) as ex:
        for i, (t, s) in enumerate(ex.map(lambda t: yahoo(t, START), tickers), 1):
            if s is not None and len(s) > 60: cols[t] = clean(s)
            if i % 100 == 0: print(i, len(cols), flush=True)
    px = pd.DataFrame(cols).sort_index()
    px = px[px.index >= pd.Timestamp(START)]
    px = px[px["SPY"].notna()]                    # trading days only
    px.astype("float32").to_parquet(CLOSES)
    print("saved", px.shape)


def top_up(workers=8):
    """Fetch the last month for every current S&P 500 member and ETF and store the new days as
    daily RETURNS in recent_returns.csv. The big base file (closes_base.parquet) is never rewritten,
    so the git history stays small; returns are unaffected by later dividend re-adjustments."""
    base_end = pd.read_parquet(BASE, columns=["SPY"]).index[-1]
    m = membership(refresh=True)
    live = sorted(set(m.iloc[-1]) | set(ETFS))
    fresh = {}
    with cf.ThreadPoolExecutor(workers) as ex:
        for t, s in ex.map(lambda t: yahoo(t, rng="1mo"), live):
            if s is not None and len(s) > 1: fresh[t] = s
    if "SPY" not in fresh:
        sys.exit("Yahoo returned no SPY prices; keeping the old data.")
    days = fresh["SPY"].index
    today = pd.Timestamp.now(tz="America/New_York")
    if days[-1] == today.normalize().tz_localize(None) and today.hour < 17:
        days = days[:-1]                              # today's bar is still moving: wait for the close
    px = pd.DataFrame(fresh).reindex(days)
    r = px.pct_change(fill_method=None)
    r = r[r.index > base_end].round(6)
    old = pd.read_csv(RECENT, index_col=0, parse_dates=True) if RECENT.exists() and RECENT.stat().st_size > 10 else None
    if old is not None:
        r = pd.concat([old[~old.index.isin(r.index)], r]).sort_index()
    if len(r):
        r.index.name = "date"
        r.to_csv(RECENT)
    return r.index[-1] if len(r) else base_end


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--full", action="store_true")
    a = ap.parse_args()
    full_build() if a.full else print("prices up to", top_up())
