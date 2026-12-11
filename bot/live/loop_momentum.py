#!/usr/bin/env python3
"""Paper book 1: ETF monthly momentum, $1,000, rebalanced on the first session of a month.

Same rule as bot/backtest/strategies.py: rank the eleven ETFs by 12-1 momentum, hold the
top three that trade above their 200-day average, equal weight; when SPY is below its own
200-day average the book holds TLT.

The loop ticks every PAPER_STEP_SECONDS (60 by default). A tick either advances one day or
sleeps. State is written atomically after every day, so a kill -9 resumes at the saved day
and never re-sends an order it already recorded.
"""

from __future__ import annotations

import bisect
import os
import sys
import time
from datetime import date

import common as C

BOOK = "momentum_state"
NAME = "momentum"
START_EQUITY = 1000.0
LOOKBACK = 252
SKIP = 21
MA_WINDOW = 200
TOP_N = 3
COST_BPS = 1.0
DEFENSIVE = "TLT"


def value_on(series: list[tuple[str, float]], day: str) -> float | None:
    """Last close on or before `day`."""
    if not series:
        return None
    idx = bisect.bisect_right(series, (day, float("inf"))) - 1
    return series[idx][1] if idx >= 0 else None


def window(series: list[tuple[str, float]], day: str, n: int) -> list[float]:
    idx = bisect.bisect_right(series, (day, float("inf")))
    return [v for _, v in series[max(0, idx - n):idx]]


def as_series(closes: dict[str, float]) -> list[tuple[str, float]]:
    return sorted((d, float(v)) for d, v in closes.items())


def signal(closes: dict[str, list[tuple[str, float]]], asof: str) -> dict[str, float]:
    scores: dict[str, float] = {}
    eligible: list[str] = []
    for ticker, series in closes.items():
        values = window(series, asof, MA_WINDOW)
        now = value_on(series, asof)
        twelve = window(series, asof, LOOKBACK + 1)
        one = window(series, asof, SKIP + 1)
        if len(values) < MA_WINDOW or now is None or len(twelve) <= LOOKBACK or len(one) <= SKIP:
            continue
        old = twelve[-(LOOKBACK + 1)]   # twelve months ago
        recent = one[-(SKIP + 1)]       # one month ago, not today
        if old <= 0:
            continue
        scores[ticker] = recent / old - 1.0
        if now > sum(values) / len(values):
            eligible.append(ticker)

    spy = closes.get("SPY", [])
    spy_now = value_on(spy, asof)
    spy_ma = window(spy, asof, MA_WINDOW)
    risk_on = bool(spy_ma) and spy_now is not None and spy_now > sum(spy_ma) / len(spy_ma)

    target = {t: 0.0 for t in closes}
    if risk_on:
        picks = sorted((t for t in eligible if t in scores), key=lambda t: scores[t], reverse=True)
        for ticker in picks[:TOP_N]:
            target[ticker] = 1.0 / TOP_N
    elif DEFENSIVE in closes:
        target[DEFENSIVE] = 1.0
    return target


def calendar(closes: dict[str, list[tuple[str, float]]]) -> list[str]:
    return [d for d, _ in closes.get("SPY", [])]


def first_session_of_month(days: list[str], day: str) -> bool:
    idx = days.index(day)
    return idx == 0 or days[idx - 1][:7] != day[:7]


def main() -> int:
    C.acquire_lock(NAME)
    C.log(NAME, f"start pid={os.getpid()} step={C.step_seconds():.0f}s")

    state = C.read_state(BOOK)
    if state is None:
        state = {
            "book": NAME, "equity": START_EQUITY, "positions": {},
            "cursor": None, "trades": 0, "order_ids": [], "days": 0,
            "started": C.now_iso(),
        }
        C.write_state(BOOK, state)
        C.log(NAME, f"new book, equity {START_EQUITY:.2f}")
    else:
        C.log(NAME, f"resume at day {state['cursor']}, equity {state['equity']:.2f}")

    closes: dict[str, list[tuple[str, float]]] = {}
    refreshed = ""
    start = C.iso(C.start_day())
    until = C.iso(C.until_day())

    while True:
        if C.stop_requested():
            C.log(NAME, "STOP file found, exit")
            return 0
        if refreshed != C.today().isoformat():
            data = C.etf_closes()
            closes = {t: as_series(s) for t, s in data.items() if s}
            refreshed = C.today().isoformat()
            C.log(NAME, f"data loaded: {len(closes)} tickers")

        days = calendar(closes)
        cursor = state["cursor"]
        upcoming = [d for d in days if d >= start and (cursor is None or d > cursor) and d <= until]
        if not upcoming:
            time.sleep(C.step_seconds())
            continue

        day = upcoming[0]
        previous = [d for d in days if d < day]
        prior = previous[-1] if previous else None

        # 1. Mark the book at today's close with yesterday's weights.
        day_change = 0.0
        if prior:
            ret = 0.0
            for ticker, weight in state["positions"].items():
                now_v = value_on(closes[ticker], day)
                prev_v = value_on(closes[ticker], prior)
                if now_v is not None and prev_v:
                    ret += weight * (now_v / prev_v - 1.0)
            state["equity"] *= 1.0 + ret
            day_change = ret

        # 2. Rebalance on the first session of the month, from data through `prior`.
        traded = 0
        if prior and first_session_of_month(days, day):
            target = signal(closes, prior)
            current = state["positions"]
            turnover = sum(abs(target.get(t, 0.0) - current.get(t, 0.0))
                           for t in set(target) | set(current))
            if turnover > 1e-9:
                for ticker in sorted(set(target) | set(current)):
                    delta = target.get(ticker, 0.0) - current.get(ticker, 0.0)
                    if abs(delta) < 1e-9:
                        continue
                    order_id = f"{day}:{ticker}:{'buy' if delta > 0 else 'sell'}"
                    if order_id in state["order_ids"]:
                        continue
                    state["order_ids"].append(order_id)
                    traded += 1
                state["equity"] *= 1.0 - turnover * (COST_BPS / 10_000.0)
                day_change -= turnover * (COST_BPS / 10_000.0)
                state["positions"] = {t: w for t, w in target.items() if w > 0}

        # 3. One row per day, then save atomically.
        spy_series = closes.get("SPY", [])
        spy_now = value_on(spy_series, day) or 0.0
        spy_prev = value_on(spy_series, prior) if prior else None
        spy_change = (spy_now / spy_prev - 1.0) if spy_prev else 0.0
        state["trades"] += traded
        state["days"] += 1
        state["cursor"] = day
        C.append_log_row(NAME, day, state["equity"], day_change, traded,
                         "SPY", spy_now, spy_change)
        C.write_state(BOOK, state)
        C.log(NAME, f"{day} equity={state['equity']:.2f} change={day_change * 100:+.2f}% "
                    f"trades={traded} positions={state['positions']}")
        time.sleep(C.step_seconds())


if __name__ == "__main__":
    sys.exit(main())
