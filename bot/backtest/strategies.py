"""The two strategies that survived research, and the one that did not.

1. ETF monthly momentum  -- cross-sectional 12-1 momentum on a broad ETF set, long only,
   monthly rebalance, cash when the market trend is down.
2. Funding carry        -- long spot, short perpetual, collect the funding the longs pay.
3. (Reference only) 1-minute crypto trading. It is not implemented: the cost arithmetic in
   RESEARCH.md settles it, and no parameter search will bring a 24 bp round trip under
   8.4 bp of typical movement.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from lib import CARRY_LEG_BPS, ETF_COST_BPS, TRADING_DAYS, eq_curve

# ------------------------------------------------------------------ ETF momentum


def month_starts(index: pd.DatetimeIndex) -> pd.DatetimeIndex:
    """First trading day of every month in the index."""
    s = pd.Series(index, index=index)
    first = s.groupby([index.year, index.month]).min()
    return pd.DatetimeIndex(sorted(first.values))


def momentum_scores(prices: pd.DataFrame, asof: pd.Timestamp,
                    lookback: int = 252, skip: int = 21) -> pd.Series:
    """12-1 momentum: return from `lookback` sessions ago to `skip` sessions ago."""
    px = prices.loc[:asof]
    if len(px) <= lookback:
        return pd.Series(dtype=float)
    recent = px.iloc[-1 - skip]      # one month ago, not today
    old = px.iloc[-1 - lookback]     # twelve months ago
    return (recent / old - 1.0).dropna()


def momentum_backtest(
    prices: pd.DataFrame,
    lookback: int = 252,
    skip: int = 21,
    top_n: int = 3,
    ma_window: int = 200,
    cost_bps: float = ETF_COST_BPS,
    defensive: str = "tlt",
    start: str | None = None,
) -> dict:
    """Long-only cross-sectional momentum, rebalanced on the first session of each month.

    An asset is eligible when it trades above its `ma_window`-day average on the signal
    date. The top `top_n` eligible assets by 12-1 momentum get equal weight. If fewer than
    `top_n` qualify, the rest sits in cash. If SPY is below its own average, the whole book
    moves to cash -- or to TLT when `defensive="tlt"`.
    """
    prices = prices.dropna(how="all")
    signal_dates = month_starts(prices.index)
    ma = prices.rolling(ma_window, min_periods=ma_window).mean() if ma_window > 1 else prices

    weights = pd.DataFrame(0.0, index=prices.index, columns=prices.columns)
    trades: list[dict] = []
    current = pd.Series(0.0, index=prices.columns)
    rebalances = 0

    for day in signal_dates:
        prior = prices.index[prices.index < day]
        if len(prior) <= max(lookback, ma_window):
            continue
        asof = prior[-1]
        scores = momentum_scores(prices, asof, lookback, skip)
        eligible = [c for c in scores.index if c in prices.columns and np.isfinite(ma.loc[asof, c])
                    and (ma_window <= 1 or prices.loc[asof, c] > ma.loc[asof, c])]
        risk_on = bool(np.isfinite(ma.loc[asof, "SPY"]) and prices.loc[asof, "SPY"] > ma.loc[asof, "SPY"])

        target = pd.Series(0.0, index=prices.columns)
        if risk_on:
            picks = scores[eligible].sort_values(ascending=False).head(top_n)
            if len(picks):
                target[picks.index] = 1.0 / top_n
        elif defensive == "tlt":
            target["TLT"] = 1.0

        # Apply from this session forward.
        mask = prices.index >= day
        weights.loc[mask] = target.values
        turnover = float((target - current).abs().sum())
        if turnover > 1e-9:
            rebalances += 1
            for sym in target.index:
                delta = float(target[sym] - current[sym])
                if abs(delta) > 1e-9:
                    trades.append({
                        "date": str(day.date()),
                        "symbol": sym,
                        "side": "buy" if delta > 0 else "sell",
                        "weight_delta": round(delta, 4),
                        "price": round(float(prices.loc[day, sym]), 4),
                    })
        current = target

    asset_returns = prices.pct_change()
    gross = (weights.shift(1) * asset_returns).sum(axis=1)
    turnover_series = weights.diff().abs().sum(axis=1)
    net = gross - turnover_series * (cost_bps / 10_000.0)

    # The window starts at `start`, but the signal may look further back than that.
    net = net.loc[weights.abs().sum(axis=1).gt(0)]
    if start:
        net = net.loc[net.index >= pd.Timestamp(start)]
    net = net.dropna()
    equity = eq_curve(net, 1000.0)
    return {
        "name": "etf_momentum",
        "params": {"lookback": lookback, "skip": skip, "top_n": top_n,
                   "ma_window": ma_window, "cost_bps": cost_bps, "defensive": defensive},
        "returns": net,
        "weights": weights,
        "equity": equity,
        "trades": trades,
        "rebalances": rebalances,
    }


def buy_and_hold(prices: pd.Series, start: str | None = None, cash: float = 1000.0) -> pd.Series:
    px = prices.dropna()
    if start:
        px = px.loc[px.index >= pd.Timestamp(start)]
    return px / px.iloc[0] * cash


# -------------------------------------------------------------------- funding carry


def carry_returns(funding: pd.Series, fee_leg_bps: float = CARRY_LEG_BPS,
                  roll_days: int = 30) -> pd.Series:
    """Daily return of long spot / short perp, before and after fees.

    A positive funding rate is paid by longs to shorts, so the short perp leg collects it.
    Fees: four legs (spot in/out, perp in/out) per roll. A monthly roll is the honest model
    for a desk that must re-post margin and rebalance basis.
    """
    f = funding.dropna().copy()
    ret = f.copy()  # 1x notional, no leverage
    if roll_days > 0:
        roll = pd.Series(False, index=f.index)
        roll.iloc[::roll_days] = True
        ret = ret - roll.astype(float) * (4 * fee_leg_bps / 10_000.0)
    return ret


def carry_backtest(spot: pd.Series, funding: pd.Series,
                   fee_leg_bps: float = CARRY_LEG_BPS, roll_days: int = 30,
                   start: str | None = None) -> dict:
    common = funding.index.intersection(spot.index)
    if start:
        common = common[common >= pd.Timestamp(start)]
    f = funding.reindex(common)
    px = spot.reindex(common).ffill()

    gross_ret = f
    net_ret = carry_returns(f, fee_leg_bps, roll_days)
    gross_eq = eq_curve(gross_ret, 1000.0)
    net_eq = eq_curve(net_ret, 1000.0)

    years = len(net_ret) / 365.0
    breakeven_daily = (4 * fee_leg_bps / 10_000.0) / max(roll_days, 1)
    return {
        "name": "funding_carry",
        "params": {"fee_leg_bps": fee_leg_bps, "roll_days": roll_days},
        "funding": f,
        "gross_returns": gross_ret,
        "net_returns": net_ret,
        "gross_equity": gross_eq,
        "net_equity": net_eq,
        "spot": px,
        "years": years,
        "gross_per_year": float(gross_ret.mean() * 365),
        "net_per_year": float(net_ret.mean() * 365),
        "breakeven_daily_rate": float(breakeven_daily),
    }


def is_long_spot_short_perp(funding: pd.Series) -> pd.Series:
    """True on days when the carry trade wants to be on (funding above break-even)."""
    return funding > 0


__all__ = [
    "TRADING_DAYS", "buy_and_hold", "carry_backtest", "carry_returns",
    "is_long_spot_short_perp", "momentum_backtest", "momentum_scores", "month_starts",
]
