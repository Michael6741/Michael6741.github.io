"""Download the extra market data the newer agents use, into data/extra/. Run on GitHub's runners
(the cloud sandbox can't reach these APIs):
  - Crypto Fear & Greed index history (alternative.me, daily since 2018)
  - Perpetual futures funding rates for BTC and ETH (Deribit, Kraken Futures, Binance if reachable)
  - BTC on-chain metrics (Coin Metrics community API)
  - Hourly BTC and ETH prices from Coinbase since 2017 (saved hourly and as 4-hour bars)
  - Deribit DVOL implied volatility (hourly since 2021) and a read-only Kalshi reachability probe
Prints which sources worked. Every source is optional.
"""
import json, sys, time
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd
import requests

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "data/extra")
OUT.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "Mozilla/5.0 (research bot)"}
report = {}


def ok(name, df, note=""):
    report[name] = {"rows": int(len(df)), "first": str(df.index.min())[:10], "last": str(df.index.max())[:10], "note": note}
    print(f"OK   {name}: {len(df)} rows {report[name]['first']} .. {report[name]['last']} {note}")


def fail(name, e):
    report[name] = {"error": str(e)[:200]}
    print(f"FAIL {name}: {str(e)[:200]}")


def fear_greed():
    r = requests.get("https://api.alternative.me/fng/", params={"limit": 0, "format": "json"}, headers=UA, timeout=30)
    r.raise_for_status()
    rows = r.json()["data"]
    s = pd.Series({pd.Timestamp(int(x["timestamp"]), unit="s").normalize(): int(x["value"]) for x in rows}).sort_index()
    s.rename("fng").to_csv(OUT / "fear_greed.csv", index_label="date")
    ok("fear_greed", s)


def deribit(inst):
    out, end = [], int(time.time() * 1000)
    start_all = int(pd.Timestamp("2018-08-01").timestamp() * 1000)
    while end > start_all:
        start = end - 30 * 86400 * 1000
        r = requests.get("https://www.deribit.com/api/v2/public/get_funding_rate_history", headers=UA, timeout=30,
                         params={"instrument_name": inst, "start_timestamp": start, "end_timestamp": end})
        r.raise_for_status()
        res = r.json().get("result", [])
        out += [(x["timestamp"], x["interest_8h"]) for x in res]
        end = start
        time.sleep(0.15)
    s = pd.Series({pd.Timestamp(t, unit="ms"): v for t, v in out}).sort_index()
    s = s[~s.index.duplicated()]
    d = s.resample("D").mean().dropna()           # average 8-hour funding rate per day
    d.rename("funding_8h").to_csv(OUT / f"funding_deribit_{inst.split('-')[0]}.csv", index_label="date")
    ok(f"funding_deribit_{inst}", d)


def kraken(sym, name):
    r = requests.get("https://futures.kraken.com/derivatives/api/v4/historicalfundingrates", params={"symbol": sym}, headers=UA, timeout=30)
    r.raise_for_status()
    rows = r.json().get("rates", [])
    s = pd.Series({pd.Timestamp(x["timestamp"]).tz_localize(None): x["relativeFundingRate"] for x in rows}).sort_index()
    d = s.resample("D").mean().dropna() * 8         # hourly relative rate -> per 8 hours
    d.rename("funding_8h").to_csv(OUT / f"funding_kraken_{name}.csv", index_label="date")
    ok(f"funding_kraken_{name}", d)


def binance(sym, name):
    out, start = [], int(pd.Timestamp("2019-09-01").timestamp() * 1000)
    while True:
        r = requests.get("https://fapi.binance.com/fapi/v1/fundingRate", params={"symbol": sym, "startTime": start, "limit": 1000},
                         headers=UA, timeout=30)
        r.raise_for_status()
        rows = r.json()
        if not rows:
            break
        out += [(x["fundingTime"], float(x["fundingRate"])) for x in rows]
        if len(rows) < 1000:
            break
        start = rows[-1]["fundingTime"] + 1
        time.sleep(0.2)
    s = pd.Series({pd.Timestamp(t, unit="ms"): v for t, v in out}).sort_index()
    d = s.resample("D").mean().dropna()
    d.rename("funding_8h").to_csv(OUT / f"funding_binance_{name}.csv", index_label="date")
    ok(f"funding_binance_{name}", d)


def coinmetrics():
    frames = {}
    for m in ("CapMVRVCur", "AdrActCnt", "HashRate", "FlowInExUSD", "FlowOutExUSD", "SplyExNtv"):
        try:
            rows, url, params = [], "https://community-api.coinmetrics.io/v4/timeseries/asset-metrics", \
                {"assets": "btc", "metrics": m, "frequency": "1d", "start_time": "2010-07-01", "page_size": 10000}
            while url:
                r = requests.get(url, params=params, headers=UA, timeout=60)
                r.raise_for_status()
                j = r.json()
                rows += j.get("data", [])
                url, params = j.get("next_page_url"), None
            s = pd.Series({pd.Timestamp(x["time"]).tz_localize(None).normalize(): float(x[m]) for x in rows if x.get(m)}).sort_index()
            frames[m] = s
            ok(f"coinmetrics_{m}", s)
        except Exception as e:
            fail(f"coinmetrics_{m}", e)
    if frames:
        pd.DataFrame(frames).to_csv(OUT / "btc_onchain_live.csv", index_label="date")


def coinbase_hourly(product):
    out, end = [], int(time.time())
    start_all = int(pd.Timestamp("2017-01-01").timestamp())
    while end > start_all:
        start = end - 300 * 3600
        r = requests.get(f"https://api.exchange.coinbase.com/products/{product}/candles", headers=UA, timeout=30,
                         params={"granularity": 3600, "start": datetime.fromtimestamp(start, timezone.utc).isoformat(),
                                 "end": datetime.fromtimestamp(end, timezone.utc).isoformat()})
        if r.status_code == 429:
            time.sleep(1); continue
        r.raise_for_status()
        out += r.json()
        end = start
        time.sleep(0.12)
    df = pd.DataFrame(out, columns=["t", "low", "high", "open", "close", "volume"]).drop_duplicates("t")
    df.index = pd.to_datetime(df.t, unit="s")
    df = df.sort_index()
    hourly = df[["open", "high", "low", "close", "volume"]]
    hourly.round(6).to_csv(OUT / f"{product.split('-')[0]}_1h.csv", index_label="time")   # the forecaster's data
    bars = df.resample("4h").agg({"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}).dropna()
    bars.round(6).to_csv(OUT / f"{product.split('-')[0]}_4h.csv", index_label="time")
    ok(f"coinbase_4h_{product}", bars)


def deribit_dvol(coin):
    """Deribit's DVOL: the options market's expected volatility for the next 30 days (like the VIX for crypto),
    hourly since 2021. The forecast lab compares it with volatility measured from past prices."""
    out, end = [], int(time.time() * 1000)
    start_all = int(pd.Timestamp("2021-03-01").timestamp() * 1000)
    while end > start_all:
        start = max(start_all, end - 900 * 3600 * 1000)
        r = requests.get("https://www.deribit.com/api/v2/public/get_volatility_index_data", headers=UA, timeout=30,
                         params={"currency": coin, "start_timestamp": start, "end_timestamp": end, "resolution": "3600"})
        r.raise_for_status()
        out += r.json().get("result", {}).get("data", [])
        end = start - 1
        time.sleep(0.15)
    df = pd.DataFrame(out, columns=["t", "open", "high", "low", "close"]).drop_duplicates("t")
    df.index = pd.to_datetime(df.t, unit="ms")
    df = df.sort_index()[["close"]].rename(columns={"close": "dvol"})
    df.to_csv(OUT / f"dvol_{coin}_1h.csv", index_label="time")
    ok(f"deribit_dvol_{coin}", df)


def kalshi_probe():
    """Read-only check that Kalshi's public market data can be reached from here, and what it looks like."""
    r = requests.get("https://api.elections.kalshi.com/trade-api/v2/markets", headers=UA, timeout=30,
                     params={"series_ticker": "KXBTCD", "status": "open", "limit": 200})
    r.raise_for_status()
    ms = r.json().get("markets", [])
    (OUT / "kalshi_probe.json").write_text(json.dumps({"count": len(ms), "sample": ms[:3]}, indent=1))
    ok("kalshi_probe", pd.Series(range(len(ms)), index=pd.date_range("2026-01-01", periods=len(ms))), f"{len(ms)} open KXBTCD markets")


for name, fn in [("fear_greed", fear_greed), ("deribit_BTC", lambda: deribit("BTC-PERPETUAL")),
                 ("deribit_ETH", lambda: deribit("ETH-PERPETUAL")), ("kraken_BTC", lambda: kraken("PF_XBTUSD", "BTC")),
                 ("kraken_ETH", lambda: kraken("PF_ETHUSD", "ETH")), ("binance_BTC", lambda: binance("BTCUSDT", "BTC")),
                 ("binance_ETH", lambda: binance("ETHUSDT", "ETH")), ("coinmetrics", coinmetrics),
                 ("coinbase_BTC", lambda: coinbase_hourly("BTC-USD")), ("coinbase_ETH", lambda: coinbase_hourly("ETH-USD")),
                 ("dvol_BTC", lambda: deribit_dvol("BTC")), ("dvol_ETH", lambda: deribit_dvol("ETH")),
                 ("kalshi_probe", kalshi_probe)]:
    try:
        fn()
    except Exception as e:
        fail(name, e)
(OUT / "sources.json").write_text(json.dumps(report, indent=1))

# Long-history data for the "beat the S&P 500" research (Ken French, Shiller, FRED, Yahoo, DefiLlama)
try:
    import fetch_research
    fetch_research.main(OUT / "research")
except Exception as e:
    fail("research", e)
(OUT / "sources.json").write_text(json.dumps(report, indent=1))
