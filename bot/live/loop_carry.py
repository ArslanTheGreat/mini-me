#!/usr/bin/env python3
"""Paper book 2: funding carry, $1,000, long spot and short perpetual on BTC and ETH.

Each day the short perp leg collects that day's funding (and pays it when funding is
negative). The book rolls monthly and pays 8 bp per leg, four legs per roll. Half the
$1,000 sits in each symbol.

The loop ticks every PAPER_STEP_SECONDS (60 by default), advances at most one day per
tick, and writes state atomically. A kill -9 resumes at the saved day.
"""

from __future__ import annotations

import bisect
import os
import sys
import time

import common as C

BOOK = "carry_state"
NAME = "carry"
START_EQUITY = 1000.0
WEIGHT = 0.5
ROLL_FEE_LEGS = 4
FEE_LEG_BPS = 8.0


def value_on(series: list[tuple[str, float]], day: str) -> float | None:
    idx = bisect.bisect_right(series, (day, float("inf"))) - 1
    return series[idx][1] if idx >= 0 else None


def main() -> int:
    C.acquire_lock(NAME)
    C.log(NAME, f"start pid={os.getpid()} step={C.step_seconds():.0f}s")

    state = C.read_state(BOOK)
    if state is None:
        state = {
            "book": NAME, "equity": START_EQUITY,
            "positions": {s: WEIGHT for s in C.CRYPTO_SYMBOLS},
            "cursor": None, "trades": 0, "order_ids": [], "days": 0,
            "funding_paid": 0.0, "fees": 0.0, "started": C.now_iso(),
        }
        C.write_state(BOOK, state)
        C.log(NAME, f"new book, equity {START_EQUITY:.2f}")
    else:
        C.log(NAME, f"resume at day {state['cursor']}, equity {state['equity']:.2f}")

    start = C.iso(C.start_day())
    until = C.iso(C.until_day())
    funding: dict[str, dict[str, float]] = {}
    spot: dict[str, dict[str, float]] = {}
    refreshed = ""

    while True:
        if C.stop_requested():
            C.log(NAME, "STOP file found, exit")
            return 0
        if refreshed != C.today().isoformat():
            for symbol in C.CRYPTO_SYMBOLS:
                funding[symbol] = C.crypto_funding(symbol)
                spot[symbol] = C.crypto_spot(symbol)
            refreshed = C.today().isoformat()
            C.log(NAME, "data loaded: " + ", ".join(
                f"{s} funding {len(funding[s])}d" for s in C.CRYPTO_SYMBOLS))

        days = sorted(set().union(*(set(v) for v in spot.values())))
        cursor = state["cursor"]
        upcoming = [d for d in days if d >= start and (cursor is None or d > cursor) and d <= until]
        if not upcoming:
            time.sleep(C.step_seconds())
            continue

        day = upcoming[0]
        rates = {s: funding[s].get(day) for s in C.CRYPTO_SYMBOLS}
        if all(v is None for v in rates.values()):
            # No funding print for this day yet; wait for the data instead of inventing it.
            time.sleep(C.step_seconds())
            continue

        carried = sum(state["positions"][s] * (rates[s] or 0.0) for s in C.CRYPTO_SYMBOLS)
        roll = day.endswith("-01") or (state["cursor"] is None and state["days"] == 0)
        fee = 0.0
        traded = 0
        if roll:
            fee = sum(state["positions"][s] * ROLL_FEE_LEGS * FEE_LEG_BPS / 10_000.0
                      for s in C.CRYPTO_SYMBOLS)
            for symbol in C.CRYPTO_SYMBOLS:
                order_id = f"{day}:{symbol}:roll"
                if order_id not in state["order_ids"]:
                    state["order_ids"].append(order_id)
                    traded += 1
            state["fees"] += fee
        state["funding_paid"] += carried

        change = carried - fee
        state["equity"] *= 1.0 + change

        previous = [d for d in days if d < day]
        prior = previous[-1] if previous else None
        btc_now = spot["BTCUSDT"].get(day, 0.0)
        btc_prev = value_on(sorted(spot["BTCUSDT"].items()), prior) if prior else None
        btc_change = (btc_now / btc_prev - 1.0) if btc_prev else 0.0

        state["trades"] += traded
        state["days"] += 1
        state["cursor"] = day
        C.append_log_row(NAME, day, state["equity"], change, traded,
                         "BTC", btc_now, btc_change)
        C.write_state(BOOK, state)
        C.log(NAME, f"{day} equity={state['equity']:.2f} change={change * 100:+.3f}% "
                    f"carry={carried * 100:+.3f}% fee={fee * 100:+.3f}% trades={traded}")
        time.sleep(C.step_seconds())


if __name__ == "__main__":
    sys.exit(main())
