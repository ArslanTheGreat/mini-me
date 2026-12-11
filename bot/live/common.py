"""Shared plumbing for the two paper loops.

Standard library only: the loops must run on a plain machine with no packages installed.

What lives here:
  * atomic JSON state writes (write temp, fsync, rename),
  * a file lock per loop, so a second copy refuses to start,
  * a small log helper, and the one-row-per-loop-per-day helper for paper-log.md,
  * keyless market data: Yahoo-adjusted CSVs from the backtest cache when present,
    otherwise the Nasdaq history endpoint (ETFs) and Binance public dumps (crypto).
"""

from __future__ import annotations

import csv
import fcntl
import io
import json
import os
import sys
import time
import urllib.error
import urllib.request
import zipfile
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

LIVE = Path(__file__).resolve().parent
STATE = LIVE / "state"
CACHE = STATE / "cache"
PAPER_LOG = LIVE / "paper-log.md"
BACKTEST_CACHE = LIVE.parent / "backtest" / "cache"

ETF_TICKERS = [
    "SPY", "QQQ", "IWM", "DIA", "EEM", "EFA",
    "GLD", "TLT", "XLE", "XLK", "XLB",
]
CRYPTO_SYMBOLS = ["BTCUSDT", "ETHUSDT"]
UA = "Mozilla/5.0 (compatible; mini-me-paper-loop/1.0)"
HONESTY = (
    "A Sharpe of 0.5 needs about 17 years of daily data for one 95% test, so a short run "
    "proves nothing. No edge is claimed here."
)

_log_fd: int | None = None


# ------------------------------------------------------------------------ time / log


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def today() -> date:
    return datetime.now(timezone.utc).date()


def iso(day: date) -> str:
    return day.isoformat()


def log(name: str, message: str) -> None:
    STATE.mkdir(parents=True, exist_ok=True)
    line = f"{now_iso()} {name}: {message}"
    print(line, flush=True)
    with (STATE / f"{name}.log").open("a") as fh:
        fh.write(line + "\n")
        fh.flush()
        os.fsync(fh.fileno())


# ----------------------------------------------------------------------------- locks


def acquire_lock(name: str) -> None:
    """Take an exclusive lock for this loop, or exit 3 because another copy owns it."""
    STATE.mkdir(parents=True, exist_ok=True)
    path = STATE / f"{name}.lock"
    fd = os.open(path, os.O_RDWR | os.O_CREAT, 0o644)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        print(f"{name}: another copy is already running ({path})", file=sys.stderr)
        raise SystemExit(3)
    os.ftruncate(fd, 0)
    os.write(fd, str(os.getpid()).encode())
    os.fsync(fd)
    global _log_fd
    _log_fd = fd  # keep it open for the life of the process


# ----------------------------------------------------------------------------- state


def state_path(name: str) -> Path:
    return STATE / f"{name}.json"


def read_state(name: str) -> dict | None:
    path = state_path(name)
    if not path.exists():
        return None
    with path.open() as fh:
        return json.load(fh)


def write_state(name: str, payload: dict) -> None:
    """Atomic: a crash leaves the old file intact, never half a file."""
    STATE.mkdir(parents=True, exist_ok=True)
    path = state_path(name)
    tmp = path.with_suffix(".json.tmp")
    with tmp.open("w") as fh:
        json.dump(payload, fh, indent=2, sort_keys=True)
        fh.write("\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp, path)
    dir_fd = os.open(STATE, os.O_RDONLY)
    try:
        os.fsync(dir_fd)
    finally:
        os.close(dir_fd)


# ------------------------------------------------------------------------ paper log


LOG_HEADER = f"""# Paper log

> {HONESTY}

Two paper books, $1,000 each, one row per book per day. `buy-and-hold` is the price of the
benchmark at that day's close: SPY for the momentum book, BTCUSDT for the carry book. ETFs
are adjusted closes when they come from the backtest cache; the Nasdaq fallback is price
only, so it understates a dividend payer by about 1.8% a year.

| date | loop | equity | day change | trades | buy-and-hold | B&H day change |
|---|---|---|---|---|---|---|
"""


def _ensure_log_header() -> None:
    if not PAPER_LOG.exists() or "| date | loop |" not in PAPER_LOG.read_text():
        PAPER_LOG.write_text(LOG_HEADER)


def append_log_row(loop: str, day: str, equity: float, day_change: float,
                   trades: int, bench_label: str, bench_price: float,
                   bench_change: float) -> bool:
    """Append one row, at most once per (loop, day). Returns True when it wrote."""
    STATE.mkdir(parents=True, exist_ok=True)
    lock_path = STATE / "paper-log.lock"
    with lock_path.open("a") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        _ensure_log_header()
        text = PAPER_LOG.read_text()
        needle = f"| {day} | {loop} |"
        if needle in text:
            return False
        row = (
            f"| {day} | {loop} | {equity:.2f} | {day_change * 100:+.2f}% | {trades} "
            f"| {bench_label} {bench_price:.2f} | {bench_change * 100:+.2f}% |\n"
        )
        with PAPER_LOG.open("a") as fh:
            fh.write(row)
            fh.flush()
            os.fsync(fh.fileno())
        return True


# ----------------------------------------------------------------------------- http


def http_get(url: str, timeout: int = 60, tries: int = 3) -> bytes | None:
    last: Exception | None = None
    for attempt in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except urllib.error.HTTPError as exc:
            if exc.code == 404:
                return None
            last = exc
        except Exception as exc:  # noqa: BLE001 - retry, then raise
            last = exc
        time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"GET {url} failed: {last}")


def _cached_json(name: str, max_age_hours: float) -> dict | None:
    path = CACHE / name
    if not path.exists():
        return None
    try:
        payload = json.loads(path.read_text())
    except json.JSONDecodeError:
        return None
    age = (datetime.now(timezone.utc) - datetime.fromisoformat(payload["fetched_at"]))
    if age > timedelta(hours=max_age_hours):
        return None
    return payload["data"]


def _save_cache(name: str, data: dict) -> None:
    CACHE.mkdir(parents=True, exist_ok=True)
    payload = {"fetched_at": datetime.now(timezone.utc).isoformat(), "data": data}
    tmp = CACHE / (name + ".tmp")
    tmp.write_text(json.dumps(payload))
    os.replace(tmp, CACHE / name)


# ------------------------------------------------------------------------- ETF data


def _etf_from_backtest_cache(ticker: str) -> dict[str, float] | None:
    path = BACKTEST_CACHE / "etf" / f"{ticker}.csv"
    if not path.exists():
        return None
    out: dict[str, float] = {}
    with path.open() as fh:
        for row in csv.DictReader(fh):
            key = "date" if "date" in row else list(row)[0]
            close = next((v for k, v in row.items() if k.lower() == "close"), None)
            if close:
                try:
                    out[str(row[key])[:10]] = float(close)
                except ValueError:
                    continue
    return out or None


def _etf_from_nasdaq(ticker: str) -> dict[str, float]:
    url = (
        "https://api.nasdaq.com/api/quote/{t}/historical?assetclass=etf"
        "&fromdate=2016-01-01&limit=9999".format(t=ticker)
    )
    raw = http_get(url)
    if raw is None:
        raise RuntimeError(f"{ticker}: Nasdaq returned nothing")
    rows = json.loads(raw)["data"]["tradesTable"]["rows"]
    out: dict[str, float] = {}
    for row in rows:
        close = (row.get("close") or "").replace("$", "").replace(",", "")
        if not close:
            continue
        month, day, year = row["date"].split("/")
        out[f"{year}-{month}-{day}"] = float(close)
    if not out:
        raise RuntimeError(f"{ticker}: Nasdaq returned no closes")
    return out


def etf_closes(tickers: list[str] | None = None, max_age_hours: float = 12) -> dict[str, dict]:
    """Daily closes per ticker. Backtest cache first (adjusted), Nasdaq as the fallback."""
    tickers = tickers or ETF_TICKERS
    payload = _cached_json("etf_history.json", max_age_hours)
    if payload is None:
        payload = {}
        for ticker in tickers:
            series = _etf_from_backtest_cache(ticker)
            if not series:
                log("common", f"{ticker}: no backtest cache, fetching Nasdaq (price only)")
                series = _etf_from_nasdaq(ticker)
            payload[ticker] = series
        _save_cache("etf_history.json", payload)
    return payload


# ---------------------------------------------------------------------- crypto data


def _monthly_zip(url: str) -> list[list[str]] | None:
    raw = http_get(url)
    if raw is None:
        return None
    with zipfile.ZipFile(io.BytesIO(raw)) as zf:
        text = zf.read(zf.namelist()[0]).decode()
    rows = list(csv.reader(io.StringIO(text)))
    if rows and not rows[0][0].replace(".", "").isdigit():
        rows = rows[1:]
    return rows


def _recent_daily(symbol: str, kind: str, days: int = 45) -> dict[str, float]:
    """Fill the days the monthly dumps do not cover yet: the current month."""
    out: dict[str, float] = {}
    for offset in range(days):
        day = (today() - timedelta(days=offset)).isoformat()
        if kind == "spot":
            url = (f"https://data.binance.vision/data/spot/daily/klines/{symbol}/1d/"
                   f"{symbol}-1d-{day}.zip")
        else:
            url = (f"https://data.binance.vision/data/futures/um/daily/fundingRate/{symbol}/"
                   f"{symbol}-fundingRate-{day}.zip")
        rows = _monthly_zip(url) or []
        for r in rows:
            if kind == "spot":
                out[day] = float(r[4])
            else:
                out[day] = out.get(day, 0.0) + float(r[2])
    return out


def _months(start: tuple[int, int], end: tuple[int, int]):
    y, m = start
    while (y, m) <= end:
        yield y, m
        m += 1
        if m == 13:
            y, m = y + 1, 1


def _last_full_month() -> tuple[int, int]:
    d = today()
    return (d.year - 1, 12) if d.month == 1 else (d.year, d.month - 1)


def _from_backtest_csv(symbol: str, kind: str) -> dict[str, float] | None:
    path = BACKTEST_CACHE / "crypto" / f"{symbol}_{kind}.csv"
    if not path.exists():
        return None
    out: dict[str, float] = {}
    if kind == "spot":
        with path.open() as fh:
            for row in csv.DictReader(fh):
                if row.get("close"):
                    out[row["date"][:10]] = float(row["close"])
    else:
        with path.open() as fh:
            for row in csv.DictReader(fh):
                ts = int(row["calc_time"])
                if ts > 10**14:
                    ts //= 1000
                day = datetime.fromtimestamp(ts / 1000, timezone.utc).date().isoformat()
                out[day] = out.get(day, 0.0) + float(row["last_funding_rate"])
    return out or None


def crypto_spot(symbol: str, max_age_hours: float = 12) -> dict[str, float]:
    payload = _cached_json(f"spot_{symbol}.json", max_age_hours)
    if payload is not None:
        return payload
    series = _from_backtest_csv(symbol, "spot")
    if not series:
        series = {}
        start = (2019, 9) if symbol == "BTCUSDT" else (2019, 11)
        for y, m in _months(start, _last_full_month()):
            rows = _monthly_zip(
                f"https://data.binance.vision/data/spot/monthly/klines/{symbol}/1d/"
                f"{symbol}-1d-{y:04d}-{m:02d}.zip"
            ) or []
            for r in rows:
                ts = int(r[0])
                if ts > 10**14:
                    ts //= 1000
                day = datetime.fromtimestamp(ts / 1000, timezone.utc).date().isoformat()
                series[day] = float(r[4])
        series.update(_recent_daily(symbol, "spot"))
    _save_cache(f"spot_{symbol}.json", series)
    return series


def crypto_funding(symbol: str, max_age_hours: float = 12) -> dict[str, float]:
    payload = _cached_json(f"funding_{symbol}.json", max_age_hours)
    if payload is not None:
        return payload
    series = _from_backtest_csv(symbol, "funding")
    if not series:
        series = {}
        start = (2019, 9) if symbol == "BTCUSDT" else (2019, 11)
        for y, m in _months(start, _last_full_month()):
            rows = _monthly_zip(
                f"https://data.binance.vision/data/futures/um/monthly/fundingRate/{symbol}/"
                f"{symbol}-fundingRate-{y:04d}-{m:02d}.zip"
            ) or []
            for r in rows:
                ts = int(r[0])
                if ts > 10**14:
                    ts //= 1000
                day = datetime.fromtimestamp(ts / 1000, timezone.utc).date().isoformat()
                series[day] = series.get(day, 0.0) + float(r[2])
        series.update(_recent_daily(symbol, "funding"))
    _save_cache(f"funding_{symbol}.json", series)
    return series


# ------------------------------------------------------------------------ scheduling


def step_seconds() -> float:
    return float(os.environ.get("PAPER_STEP_SECONDS", "60"))


def start_day() -> date:
    raw = os.environ.get("PAPER_START")
    return date.fromisoformat(raw) if raw else today()


def until_day() -> date:
    raw = os.environ.get("PAPER_UNTIL")
    return date.fromisoformat(raw) if raw else today()


def stop_requested() -> bool:
    return (STATE / "STOP").exists()
