"""Download and cache the data the backtests need.

Sources (both keyless):
  * ETFs  -- Yahoo Finance daily adjusted closes, via yfinance.
  * Crypto -- Binance public data dumps (data.binance.vision): spot daily klines and
              perpetual funding rates. The Binance REST API replies 451 from this host,
              so we use the month-by-month CSV dumps instead.

Cache layout (gitignored):
  cache/etf/<TICKER>.csv                  date,open,high,low,close,volume
  cache/crypto/<SYMBOL>_spot.csv          date,open,high,low,close,volume
  cache/crypto/<SYMBOL>_funding.csv       calc_time,funding_interval_hours,last_funding_rate

Usage:
  python3 bot/backtest/fetch_data.py            # use the cache, download what is missing
  python3 bot/backtest/fetch_data.py --force    # download everything again
"""

from __future__ import annotations

import argparse
import csv
import io
import sys
import time
import urllib.error
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date
from pathlib import Path

BASE = Path(__file__).resolve().parent
CACHE = BASE / "cache"

ETF_TICKERS = [
    "SPY", "QQQ", "IWM", "DIA", "EEM", "EFA",
    "GLD", "TLT", "XLE", "XLK", "XLB",
]
ETF_START = "1993-01-01"  # each ETF starts when it lists; the test lets it enter then
CRYPTO_SYMBOLS = ["BTCUSDT", "ETHUSDT"]
SPOT_START = (2017, 8)
FUNDING_START = {"BTCUSDT": (2019, 9), "ETHUSDT": (2019, 11)}

VISION = "https://data.binance.vision/data"
UA = "Mozilla/5.0 (compatible; mini-me-paper-backtest/1.0)"


def _get(url: str, timeout: int = 45) -> bytes | None:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None
        raise


def _months(start: tuple[int, int], end: tuple[int, int]) -> list[tuple[int, int]]:
    out = []
    y, m = start
    while (y, m) <= end:
        out.append((y, m))
        m += 1
        if m == 13:
            y, m = y + 1, 1
    return out


def _last_full_month() -> tuple[int, int]:
    """The newest month whose monthly dump must exist: the one before this month."""
    today = date.today()
    return (today.year - 1, 12) if today.month == 1 else (today.year, today.month - 1)


# --------------------------------------------------------------------------- ETFs


def fetch_etf(ticker: str, force: bool = False) -> Path:
    path = CACHE / "etf" / f"{ticker}.csv"
    if path.exists() and not force:
        return path
    path.parent.mkdir(parents=True, exist_ok=True)

    try:
        import yfinance as yf

        for attempt in range(3):
            frame = yf.download(
                ticker, start=ETF_START, progress=False, auto_adjust=True, threads=False
            )
            if not frame.empty:
                break
            time.sleep(3 * (attempt + 1))
        if frame.empty:
            raise RuntimeError("yfinance returned no rows")
        if hasattr(frame.columns, "nlevels") and frame.columns.nlevels > 1:
            frame.columns = frame.columns.get_level_values(0)
        frame = frame[["Open", "High", "Low", "Close", "Volume"]].dropna(subset=["Close"])
        frame.index.name = "date"
        frame.to_csv(path, date_format="%Y-%m-%d")
        return path
    except Exception as exc:  # noqa: BLE001 - fall back to a second source, never invent data
        print(f"  {ticker}: Yahoo failed ({exc}); trying Nasdaq", file=sys.stderr)
        return _fetch_etf_nasdaq(ticker, path)


def _fetch_etf_nasdaq(ticker: str, path: Path) -> Path:
    """Nasdaq keeps about ten years. Enough for a 12-month lookback, not for 2005."""
    import json

    url = (
        "https://api.nasdaq.com/api/quote/{t}/historical?assetclass=etf"
        "&fromdate={s}&limit=9999".format(t=ticker, s=ETF_START)
    )
    raw = _get(url)
    if raw is None:
        raise RuntimeError(f"{ticker}: both data sources failed")
    rows = json.loads(raw)["data"]["tradesTable"]["rows"]
    rows = [r for r in rows if r.get("close")]
    rows.reverse()
    with path.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["date", "open", "high", "low", "close", "volume"])
        for r in rows:
            month, day, year = r["date"].split("/")
            clean = lambda v: (v or "").replace("$", "").replace(",", "")  # noqa: E731
            w.writerow([
                f"{year}-{month}-{day}",
                clean(r.get("open")),
                clean(r.get("high")),
                clean(r.get("low")),
                clean(r.get("close")),
                clean(r.get("volume")),
            ])
    return path


# ------------------------------------------------------------------------- crypto


def _fetch_zip_csv(url: str) -> list[list[str]] | None:
    raw = _get(url)
    if raw is None:
        return None
    with zipfile.ZipFile(io.BytesIO(raw)) as zf:
        name = zf.namelist()[0]
        text = zf.read(name).decode("utf-8")
    rows = list(csv.reader(io.StringIO(text)))
    if rows and not rows[0][0].replace(".", "").isdigit():
        rows = rows[1:]  # header, if the dump carries one
    return rows


def fetch_funding(symbol: str, force: bool = False) -> Path:
    path = CACHE / "crypto" / f"{symbol}_funding.csv"
    if path.exists() and not force:
        return path
    path.parent.mkdir(parents=True, exist_ok=True)

    months = _months(FUNDING_START[symbol], _last_full_month())

    def one(ym: tuple[int, int]) -> list[list[str]]:
        y, m = ym
        url = (
            f"{VISION}/futures/um/monthly/fundingRate/{symbol}/"
            f"{symbol}-fundingRate-{y:04d}-{m:02d}.zip"
        )
        for attempt in range(3):
            try:
                return _fetch_zip_csv(url) or []
            except Exception:  # noqa: BLE001 - retry, then skip this month
                time.sleep(1 + attempt)
        print(f"  {symbol} funding {y}-{m:02d}: skipped", file=sys.stderr)
        return []

    rows: list[list[str]] = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = {pool.submit(one, ym): ym for ym in months}
        for fut in as_completed(futures):
            rows.extend(fut.result())
    rows = sorted({tuple(r) for r in rows if len(r) >= 3})
    with path.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["calc_time", "funding_interval_hours", "last_funding_rate"])
        w.writerows(rows)
    return path


def fetch_spot(symbol: str, force: bool = False) -> Path:
    path = CACHE / "crypto" / f"{symbol}_spot.csv"
    if path.exists() and not force:
        return path
    path.parent.mkdir(parents=True, exist_ok=True)

    months = _months(SPOT_START, _last_full_month())

    def one(ym: tuple[int, int]) -> list[list[str]]:
        y, m = ym
        url = (
            f"{VISION}/spot/monthly/klines/{symbol}/1d/"
            f"{symbol}-1d-{y:04d}-{m:02d}.zip"
        )
        for attempt in range(3):
            try:
                return _fetch_zip_csv(url) or []
            except Exception:  # noqa: BLE001
                time.sleep(1 + attempt)
        print(f"  {symbol} spot {y}-{m:02d}: skipped", file=sys.stderr)
        return []

    rows: list[list[str]] = []
    with ThreadPoolExecutor(max_workers=6) as pool:
        futures = {pool.submit(one, ym): ym for ym in months}
        for fut in as_completed(futures):
            rows.extend(fut.result())

    out = []
    for r in sorted({tuple(r) for r in rows if len(r) >= 6}):
        ts = int(r[0])
        if ts > 10**14:      # newer dumps use microseconds
            ts //= 1000
        out.append([
            date.fromtimestamp(ts // 1000).isoformat(),
            r[1], r[2], r[3], r[4], r[5],
        ])
    with path.open("w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["date", "open", "high", "low", "close", "volume"])
        w.writerows(out)
    return path


# --------------------------------------------------------------------------- main


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--force", action="store_true", help="ignore the cache and download again")
    args = ap.parse_args(argv)

    CACHE.mkdir(parents=True, exist_ok=True)
    print(f"cache: {CACHE}")

    with ThreadPoolExecutor(max_workers=3) as pool:
        jobs = [pool.submit(fetch_etf, t, args.force) for t in ETF_TICKERS]
        jobs += [pool.submit(fetch_spot, s, args.force) for s in CRYPTO_SYMBOLS]
        jobs += [pool.submit(fetch_funding, s, args.force) for s in CRYPTO_SYMBOLS]
        for job in as_completed(jobs):
            try:
                p = job.result()
                n = sum(1 for _ in p.open()) - 1
                print(f"  {p.relative_to(BASE)}: {n} rows")
            except Exception as exc:  # noqa: BLE001
                print(f"  FAILED: {exc}", file=sys.stderr)
                return 1
    print("done")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
