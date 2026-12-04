"""Long-history research data for the "beat the S&P 500" study, into data/extra/research/.

Called at the end of bot/fetch_extra.py (so it runs in the fetch-extra workflow, on the PC or GitHub),
or by hand:  python bot/fetch_research.py data/extra/research

Every source is free and optional; the script prints which ones worked and writes sources.json.
  - Ken French data library (Dartmouth): daily US market, size, value, profitability, investment and
    momentum factors plus the T-bill rate, since 1926. The factors are built from company fundamentals,
    so they stand in for a fundamentals database we can't download for free.
  - Robert Shiller's monthly S&P data since 1871 (price, dividends, earnings, CPI, CAPE), GitHub mirror.
  - FRED (St. Louis Fed): unemployment, jobless claims, yield curve, credit spreads, VIX, financial
    conditions, Fed balance sheet, money supply, full history.
  - Yahoo Finance daily prices for long index history (^GSPC since 1927, ^VIX, ^VIX3M) and the ETFs a
    strategy would actually buy (2x/3x index funds, factor funds, equal weight, Bitcoin ETF).
  - DefiLlama: total stablecoin supply since 2017 (money waiting to buy crypto).
"""
import io, json, sys, time, zipfile
from pathlib import Path

import pandas as pd
import requests

UA = {"User-Agent": "Mozilla/5.0 (research bot)"}
FRENCH = "https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/{}_CSV.zip"
FRENCH_SETS = {"ff3_daily": "F-F_Research_Data_Factors_daily",
               "ff5_daily": "F-F_Research_Data_5_Factors_2x3_daily",
               "mom_daily": "F-F_Momentum_Factor_daily",
               # long-only portfolios a fund could actually hold (value-weighted, first table in each file)
               "mom10_daily": "10_Portfolios_Prior_12_2_Daily",
               "op_daily": "Portfolios_Formed_on_OP_Daily",
               "size_daily": "Portfolios_Formed_on_ME_Daily",
               "ind10_daily": "10_Industry_Portfolios_Daily"}
SHILLER = "https://raw.githubusercontent.com/datasets/s-and-p-500/main/data/data.csv"
FRED = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={}"
FRED_SERIES = ["UNRATE", "ICSA", "T10Y3M", "T10Y2Y", "BAA10Y", "BAA", "AAA", "VIXCLS", "NFCI", "WALCL",
               "M2SL", "DTB3", "DGS10", "INDPRO", "SAHMREALTIME", "USREC", "CPIAUCSL", "PERMIT"]
YAHOO = "https://query1.finance.yahoo.com/v8/finance/chart/{}"
YAHOO_TICKERS = ["^GSPC", "^NDX", "^VIX", "^VIX3M", "SPY", "QQQ", "SSO", "UPRO", "QLD", "TQQQ", "RSP", "MTUM",
                 "QUAL", "USMV", "VLUE", "SPLV", "SPHB", "BIL", "TLT", "GLD", "BTC-USD", "ETH-USD", "IBIT"]
STABLES = "https://stablecoins.llama.fi/stablecoincharts/all"


def main(out):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    report = {}

    def ok(name, df):
        report[name] = {"rows": int(len(df)), "first": str(df.index.min())[:10], "last": str(df.index.max())[:10]}
        print(f"OK   research {name}: {len(df)} rows {report[name]['first']} .. {report[name]['last']}")

    def fail(name, e):
        report[name] = {"error": str(e)[:200]}
        print(f"FAIL research {name}: {str(e)[:200]}")

    def get(url, **kw):
        for attempt in range(4):
            try:
                r = requests.get(url, headers=UA, timeout=90, **kw)
                if r.status_code == 429:
                    time.sleep(5 * (attempt + 1)); continue
                r.raise_for_status()
                return r
            except requests.RequestException:
                if attempt == 3: raise
                time.sleep(3 * (attempt + 1))
        raise RuntimeError(f"gave up on {url}")

    # Ken French factors: percent per day -> fraction
    for name, file in FRENCH_SETS.items():
        try:
            z = zipfile.ZipFile(io.BytesIO(get(FRENCH.format(file)).content))
            text = z.read(z.namelist()[0]).decode("latin-1").splitlines()
            start = next(i for i, l in enumerate(text) if l.strip()[:8].isdigit()) - 1
            rows = []
            for l in text[start + 1:]:
                p = [x.strip() for x in l.split(",")]
                if not p[0].isdigit() or len(p[0]) != 8: break
                rows.append(p)
            cols = ["date"] + [c.strip() for c in text[start].split(",")[1:]]
            df = pd.DataFrame(rows, columns=cols)
            df["date"] = pd.to_datetime(df["date"], format="%Y%m%d")
            df = df.set_index("date").astype(float) / 100
            df.round(6).to_csv(out / f"french_{name}.csv")
            ok(f"french_{name}", df)
        except Exception as e:
            fail(f"french_{name}", e)

    try:
        df = pd.read_csv(io.StringIO(get(SHILLER).text), parse_dates=["Date"]).set_index("Date")
        df.to_csv(out / "shiller_monthly.csv", index_label="date")
        ok("shiller_monthly", df)
    except Exception as e:
        fail("shiller_monthly", e)

    frames = {}
    for sid in FRED_SERIES:
        try:
            s = pd.read_csv(io.StringIO(get(FRED.format(sid)).text), index_col=0, parse_dates=True, na_values=".").iloc[:, 0]
            frames[sid] = s.dropna()
            ok(f"fred_{sid}", frames[sid])
            time.sleep(1)
        except Exception as e:
            fail(f"fred_{sid}", e)
    if frames:
        pd.DataFrame(frames).sort_index().to_csv(out / "fred.csv", index_label="date")

    closes = {}
    for t in YAHOO_TICKERS:
        try:
            r = get(YAHOO.format(t), params={"interval": "1d", "period1": -1325635200, "period2": int(time.time()),
                                              "events": "div,splits"})
            res = r.json()["chart"]["result"][0]
            idx = pd.to_datetime(res["timestamp"], unit="s").normalize()
            adj = res["indicators"].get("adjclose", [{}])[0].get("adjclose") or res["indicators"]["quote"][0]["close"]
            s = pd.Series(adj, index=idx, dtype=float).dropna()
            closes[t] = s[~s.index.duplicated(keep="last")]
            ok(f"yahoo_{t}", closes[t])
            time.sleep(0.5)
        except Exception as e:
            fail(f"yahoo_{t}", e)
    if closes:
        pd.DataFrame(closes).sort_index().round(6).to_csv(out / "yahoo_daily.csv", index_label="date")

    try:
        rows = get(STABLES).json()
        s = pd.Series({pd.Timestamp(int(x["date"]), unit="s").normalize():
                       float(x.get("totalCirculatingUSD", {}).get("peggedUSD", 0)) for x in rows}).sort_index()
        s.rename("stablecoin_usd").to_csv(out / "stablecoins.csv", index_label="date")
        ok("stablecoins", s)
    except Exception as e:
        fail("stablecoins", e)

    (out / "sources.json").write_text(json.dumps(report, indent=1))
    return report


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/extra/research")
