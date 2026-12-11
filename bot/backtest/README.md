# Backtest

Reproduces the two survivors from [../RESEARCH.md](../RESEARCH.md) and compares each with
buy and hold. Python 3.10+, `pandas`, `numpy`, `yfinance`.

```bash
python3 -m pip install -r bot/requirements.txt
python3 bot/backtest/fetch_data.py     # ~11 ETFs + 2 crypto pairs, a few minutes
python3 bot/backtest/walkforward.py    # prints the report, writes results/
python3 bot/backtest/walkforward.py --grid   # parameter sensitivity, context only
```

`fetch_data.py` caches to `cache/` and does nothing when the files exist. Use `--force` to
download again. `cache/` and `results/` are gitignored: they are rebuilt, not carried.

## Data

- **ETFs** — Yahoo Finance daily adjusted closes through `yfinance`: SPY, QQQ, IWM, DIA,
  EEM, EFA, GLD, TLT, XLE, XLK, XLB, from 1993. An ETF enters the universe when it lists.
  If Yahoo refuses, `fetch_data.py` falls back to the Nasdaq history endpoint, which keeps
  about ten years and is not dividend adjusted.
- **Crypto** — Binance public dumps on `data.binance.vision`: 1-day spot klines and the
  8-hour funding rates, summed per day. The Binance REST API answers 451 from this host.
  Funding dumps before 2020-01 are not published, so the carry test starts there.

## Rules

- **Momentum.** Monthly, on the first session: rank every eligible ETF by
  12-1 return, hold the top three at equal weight, only those above their 200-day average.
  When SPY is below its own 200-day average the book holds TLT. Cost 1 bp per unit of
  turnover.
- **Carry.** Long spot, short perpetual, 1x notional. The short leg collects the day's
  funding. A monthly roll costs four legs at 8 bp each, about 3.8% a year. Break-even
  funding is about 0.0107% a day.
- **Buy and hold.** SPY for momentum; the BTC spot close for context. Both are dividend or
  price series as stated, and the report says which.

## Statistics

`lib.stats` reports CAGR, annualised volatility, Sharpe (daily mean over daily standard
deviation, times √252, risk-free rate 0), t-statistic, and max drawdown on daily closes. A
Sharpe of 0.5 needs about 17 years of daily data for one 95% test, so a shorter sample is
reported as a shorter sample, never as proof.
