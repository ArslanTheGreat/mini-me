"""Shared helpers for the backtests: loading, statistics and formatting.

Everything here is deliberately small and explicit. A reader must be able to check any
number in the report against the code below.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
import pandas as pd

BASE = Path(__file__).resolve().parent
CACHE = BASE / "cache"
RESULTS = BASE / "results"

TRADING_DAYS = 252
# ETF monthly rebalance: 1 bp per unit of turnover, one way.
ETF_COST_BPS = 1.0
# Funding carry: fee per leg, one way. Four legs per roll. 8 bp is the blended taker
# cost of a BTC/ETH spot leg and a perp leg with an exchange fee discount.
CARRY_LEG_BPS = 8.0


# ------------------------------------------------------------------------ loading


def _read_prices(path: Path) -> pd.Series:
    frame = pd.read_csv(path, parse_dates=["date"], index_col="date")
    frame.columns = [str(c).strip().lower() for c in frame.columns]
    s = pd.to_numeric(frame["close"], errors="coerce").dropna()
    s.index = pd.to_datetime(s.index).tz_localize(None)
    return s.sort_index()


def load_etfs(tickers: list[str]) -> pd.DataFrame:
    """Adjusted daily closes, one column per ticker, on a common date index."""
    cols = {}
    for t in tickers:
        path = CACHE / "etf" / f"{t}.csv"
        if not path.exists():
            raise SystemExit(f"missing {path}; run bot/backtest/fetch_data.py")
        cols[t] = _read_prices(path)
    out = pd.DataFrame(cols).sort_index()
    return out.ffill(limit=5)


def load_spot(symbol: str) -> pd.Series:
    path = CACHE / "crypto" / f"{symbol}_spot.csv"
    if not path.exists():
        raise SystemExit(f"missing {path}; run bot/backtest/fetch_data.py")
    return _read_prices(path)


def load_funding(symbol: str) -> pd.Series:
    """Daily total funding rate paid by longs (sum of the day's 8-hour prints)."""
    path = CACHE / "crypto" / f"{symbol}_funding.csv"
    if not path.exists():
        raise SystemExit(f"missing {path}; run bot/backtest/fetch_data.py")
    frame = pd.read_csv(path)
    frame["date"] = pd.to_datetime(frame["calc_time"], unit="ms").dt.tz_localize(None).dt.normalize()
    frame["rate"] = pd.to_numeric(frame["last_funding_rate"], errors="coerce")
    return frame.dropna(subset=["rate"]).groupby("date")["rate"].sum().sort_index()


# ---------------------------------------------------------------------- statistics


def daily_returns(equity: pd.Series) -> pd.Series:
    return equity.pct_change().dropna()


def max_drawdown(equity: pd.Series) -> float:
    peak = equity.cummax()
    return float((equity / peak - 1.0).min())


def stats(equity: pd.Series) -> dict:
    """Annualised return, Sharpe, t-stat, drawdown and volatility of an equity curve."""
    equity = equity.dropna()
    if len(equity) < 3:
        raise ValueError("need at least three points")
    r = daily_returns(equity)
    n = len(r)
    years = n / TRADING_DAYS
    growth = float(equity.iloc[-1] / equity.iloc[0])
    cagr = growth ** (1 / years) - 1 if years > 0 and growth > 0 else float("nan")
    vol = float(r.std(ddof=1) * math.sqrt(TRADING_DAYS))
    sharpe = float(r.mean() / r.std(ddof=1) * math.sqrt(TRADING_DAYS)) if r.std(ddof=1) else 0.0
    t_stat = float(r.mean() / r.std(ddof=1) * math.sqrt(n)) if r.std(ddof=1) else 0.0
    return {
        "n_days": int(n),
        "start": str(equity.index[0].date()),
        "end": str(equity.index[-1].date()),
        "total_return": round(growth - 1, 4),
        "cagr": round(cagr, 4),
        "vol": round(vol, 4),
        "sharpe": round(sharpe, 3),
        "t_stat": round(t_stat, 2),
        "max_drawdown": round(max_drawdown(equity), 4),
    }


def yearly(equity: pd.Series) -> pd.DataFrame:
    """Calendar-year return per year, for the walk-forward table."""
    equity = equity.dropna()
    rows = []
    for year, chunk in equity.groupby(equity.index.year):
        start, end = chunk.iloc[0], chunk.iloc[-1]
        rows.append({"year": int(year), "return": end / start - 1, "sharpe": stats(
            equity.loc[chunk.index]
        )["sharpe"] if len(chunk) > 5 else float("nan")})
    return pd.DataFrame(rows).set_index("year")


# ---------------------------------------------------------------------- formatting


def fmt_pct(x: float, digits: int = 1) -> str:
    return f"{x * 100:.{digits}f}%"


def save_json(name: str, payload: dict) -> Path:
    RESULTS.mkdir(parents=True, exist_ok=True)
    path = RESULTS / name
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    return path


def eq_curve(returns: pd.Series, start: float = 1.0) -> pd.Series:
    """Compound a return series into an equity curve."""
    return (1.0 + returns.fillna(0.0)).cumprod().mul(start)
