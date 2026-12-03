"""Download daily crypto prices (USD) from Yahoo Finance's public chart API.

Universe = coins that were in the top ~30 by market cap at some point since 2014,
INCLUDING ones that later collapsed or were delisted (LUNA, FTT, BSV, etc.) to limit
survivorship bias. Output: data/prices.parquet (date x symbol close, plus volume).
"""
import re, sys, time, concurrent.futures as cf
from pathlib import Path
import pandas as pd, requests

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / "data" / "cache"
YAHOO = "https://query1.finance.yahoo.com/v8/finance/chart/{}-USD"
UA = {"User-Agent": "Mozilla/5.0"}

UNIVERSE = """BTC ETH XRP LTC BCH ADA DOT LINK XLM DOGE BNB EOS TRX XMR DASH NEO ETC XEM
BSV VET ATOM XTZ ZEC QTUM OMG ICX LSK WAVES BTG ONT ZRX BAT DCR STEEM XVG SC STRAX
SOL AVAX FIL ALGO FTT AAVE THETA EGLD HBAR ICP NEAR SHIB OP TON
CRO XDC KAS LEO OKB MKR SAND MANA AXS CHZ KSM CAKE RUNE SNX CRV ENJ HNT KLAY
MINA FLOW XCH CEL CELO ZIL HOT RVN DGB BCN REP BTS ARDR STORJ INJ XNO RENDER LUNC
UNI7083 POL28321 GRT6719 APT21794 SUI20947 PEPE24478 IMX10603 STX4847 TAO22974 COMP5692
ARB11841 HYPE32196""".split()
# Some Yahoo ids carry a numeric suffix (UNI7083 = Uniswap); strip it for display.
def clean(sym):
    return re.sub(r"\d{4,}$", "", sym)


def download_one(sym):
    out = CACHE / f"{sym}.csv"
    if out.exists():
        return sym, "cached"
    for attempt in range(5):
        try:
            r = requests.get(YAHOO.format(sym), headers=UA, timeout=30,
                             params={"period1": 1262304000, "period2": int(time.time()), "interval": "1d"})
            if r.status_code == 404:
                out.write_text(""); return sym, "missing"
            if r.status_code == 429:
                time.sleep(4 * (attempt + 1)); continue
            r.raise_for_status()
            res = r.json()["chart"]["result"]
            if not res or "timestamp" not in res[0]:
                out.write_text(""); return sym, "missing"
            res = res[0]; q = res["indicators"]["quote"][0]
            df = pd.DataFrame({"date": pd.to_datetime(res["timestamp"], unit="s").normalize(),
                               "open": q["open"], "high": q["high"], "low": q["low"],
                               "close": q["close"], "volume": q["volume"]})
            df = df.dropna(subset=["close"]).drop_duplicates("date", keep="last")
            df.to_csv(out, index=False)
            return sym, f"ok {len(df)} {df.date.min().date()}"
        except Exception as e:
            time.sleep(2)
    return sym, "failed"


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    with cf.ThreadPoolExecutor(4) as ex:
        for sym, st in ex.map(download_one, UNIVERSE):
            print(sym, st, flush=True)
    frames = []
    for f in CACHE.glob("*.csv"):
        if f.stat().st_size == 0:
            continue
        d = pd.read_csv(f, parse_dates=["date"]); d["symbol"] = clean(f.stem)
        frames.append(d)
    df = pd.concat(frames)
    df.to_parquet(ROOT / "data" / "prices.parquet")
    print("rows", len(df), "symbols", df.symbol.nunique())


if __name__ == "__main__":
    main()
