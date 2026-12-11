"""Walk-forward evaluation of the two survivors, against buy-and-hold.

The momentum rule has no fitted parameters, so walk-forward here means: freeze the rule,
then measure it one calendar year at a time on data the rule had not seen when the year
began. The yearly table shows whether the result comes from one lucky year or from the
whole sample. The carry book is measured the same way.

Usage:
  python3 bot/backtest/walkforward.py
  python3 bot/backtest/walkforward.py --grid     # parameter sensitivity, same data
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fetch_data import CRYPTO_SYMBOLS, ETF_TICKERS  # noqa: E402
from lib import load_etfs, load_funding, load_spot, save_json, stats, yearly  # noqa: E402
from strategies import buy_and_hold, carry_backtest, momentum_backtest  # noqa: E402

HONESTY = (
    "A Sharpe of 0.5 needs about 17 years of daily data for one 95% test. "
    "A short run proves nothing."
)


def _row(label: str, s: dict) -> str:
    return (
        f"| {label} | {s['cagr'] * 100:.1f}% | {s['vol'] * 100:.1f}% | {s['sharpe']:.2f} "
        f"| {s['max_drawdown'] * 100:.1f}% | {s['t_stat']:.2f} | {s['n_days']} |"
    )


def momentum_section(prices: pd.DataFrame) -> tuple[str, dict]:
    res = momentum_backtest(prices, start="1994-01-01")
    spy_eq = buy_and_hold(prices["SPY"], start=str(res["equity"].index[0].date()))
    m = stats(res["equity"])
    b = stats(spy_eq)
    per_year = yearly(res["equity"])
    spy_year = yearly(spy_eq)

    lines = [
        "## ETF monthly momentum (12-1, top 3, 200-day filter)",
        "",
        "| Book | CAGR | Vol | Sharpe | Max DD | t | Days |",
        "|---|---|---|---|---|---|---|",
        _row("Momentum, net of 1 bp/turnover", m),
        _row("SPY buy and hold", b),
        "",
        "| Year | Momentum | SPY |",
        "|---|---|---|",
    ]
    for year in per_year.index:
        spy_ret = spy_year.loc[year, "return"] if year in spy_year.index else float("nan")
        lines.append(f"| {year} | {per_year.loc[year, 'return'] * 100:.1f}% | {spy_ret * 100:.1f}% |")
    years_win = sum(
        1 for y in per_year.index
        if y in spy_year.index and per_year.loc[y, "return"] > spy_year.loc[y, "return"]
    )
    lines += [
        "",
        f"Rebalances: {res['rebalances']}. Trades: {len(res['trades'])}. "
        f"Years ahead of SPY: {years_win} of {len(per_year)}.",
        "",
    ]
    payload = {
        "momentum": m, "spy_buy_hold": b,
        "params": res["params"], "rebalances": res["rebalances"],
        "trades": len(res["trades"]),
        "years_ahead_of_spy": f"{years_win}/{len(per_year)}",
        "yearly": {int(y): round(float(per_year.loc[y, "return"]), 4) for y in per_year.index},
    }
    return "\n".join(lines), payload


def carry_section() -> tuple[str, dict]:
    lines = [
        "## Funding carry (long spot, short perp)",
        "",
        "| Book | Gross/yr | Net/yr | Sharpe (net) | Max DD (net) | Days |",
        "|---|---|---|---|---|---|",
    ]
    payload: dict = {}
    for sym in CRYPTO_SYMBOLS:
        spot = load_spot(sym)
        funding = load_funding(sym)
        res = carry_backtest(spot, funding)
        net_stats = stats(res["net_equity"])
        gross_per_year = res["gross_per_year"]
        lines.append(
            f"| {sym} | {gross_per_year * 100:.1f}% | {res['net_per_year'] * 100:.1f}% "
            f"| {net_stats['sharpe']:.2f} | {net_stats['max_drawdown'] * 100:.1f}% "
            f"| {net_stats['n_days']} |"
        )
        payload[sym] = {
            **net_stats,
            "gross_per_year": round(gross_per_year, 4),
            "net_per_year": round(float(res["net_per_year"]), 4),
            "breakeven_daily_rate": round(res["breakeven_daily_rate"], 8),
            "days_funding_below_breakeven": int(
                (res["funding"] < res["breakeven_daily_rate"]).sum()
            ),
        }
    lines += [
        "",
        "Fees: 8 bp per leg, 4 legs per monthly roll (spot in/out, perp in/out) = about "
        "3.8% a year. When average daily funding falls under about 0.0107% (0.32% a month), "
        "that fee is larger than the carry.",
        "",
    ]
    return "\n".join(lines), payload


def grid_section(prices: pd.DataFrame) -> tuple[str, dict]:
    lines = [
        "## Parameter sensitivity (in-sample, for context only)",
        "",
        "| lookback | skip | top_n | CAGR | Sharpe | Max DD |",
        "|---|---|---|---|---|---|",
    ]
    payload = {}
    for lookback in (126, 252):
        for skip in (0, 21):
            for top_n in (2, 3, 5):
                res = momentum_backtest(prices, lookback=lookback, skip=skip or 1,
                                        top_n=top_n, start="1994-01-01")
                s = stats(res["equity"])
                key = f"l{lookback}_s{skip}_n{top_n}"
                payload[key] = s
                lines.append(
                    f"| {lookback} | {skip} | {top_n} | {s['cagr'] * 100:.1f}% "
                    f"| {s['sharpe']:.2f} | {s['max_drawdown'] * 100:.1f}% |"
                )
    lines += [
        "",
        "A grid is a map of the data, not evidence. Every cell shares the same sample.",
        "",
    ]
    return "\n".join(lines), payload


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--grid", action="store_true", help="also print the parameter grid")
    args = ap.parse_args(argv)

    prices = load_etfs(ETF_TICKERS)
    print(f"ETF data: {prices.index[0].date()} to {prices.index[-1].date()}, "
          f"{len(prices)} rows, {prices.shape[1]} tickers")

    mom_md, mom = momentum_section(prices)
    carry_md, carry = carry_section()
    report = ["# Walk-forward results", "", HONESTY, "", mom_md, carry_md]
    out = {"momentum": mom, "carry": carry, "honesty": HONESTY,
           "window": {"start": str(prices.index[0].date()), "end": str(prices.index[-1].date())}}

    if args.grid:
        grid_md, grid = grid_section(prices)
        report.append(grid_md)
        out["grid"] = grid

    text = "\n".join(report)
    print()
    print(text)
    (Path(__file__).resolve().parent / "results").mkdir(exist_ok=True)
    (Path(__file__).resolve().parent / "results" / "report.md").write_text(text)
    print(f"wrote {save_json('summary.json', out)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
