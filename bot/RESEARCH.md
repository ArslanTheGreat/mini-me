# Research verdict

These numbers come from the earlier build and are the point of this work. They are carried
here unchanged. A rebuild of the same rules on this repository's data is in the next
section; where it disagrees, the disagreement is written down, not smoothed over.

## 1. A 1-minute crypto loop cannot win on cost — closed

A round trip costs about **24 basis points**. The typical 1-minute BTC movement is
**8.4 basis points**. That leaves **−11.4 bp net per trade**, measured over **1,006,560
one-minute bars**. The best gross result in the search was **+0.63 bp**, and the Sharpe was
**−1.47**.

This is a cost problem, not a signal problem. A strategy that must clear 24 bp per round
trip from a market that usually moves 8.4 bp per minute loses before any cleverness. No
parameter search fixes it, and this repository does not implement it. Do not resurrect it.

## 2. ETF monthly momentum survived

| Book | CAGR | Sharpe | Max drawdown | t-stat |
|---|---|---|---|---|
| ETF monthly momentum | 11.1% | 0.67 | −31.9% | 3.82 |
| SPY buy and hold | 9.5% | 0.65 | −46.4% | — |

The rule: rank a broad ETF set by 12-1 momentum, hold the leaders, rebalance monthly.
Sharpe is slightly better than SPY, the drawdown is much shallower, and the t-statistic is
above 3. It survived the test; it did not become a certain edge.

## 3. Funding carry survived

Long spot, short perpetual future, collect the funding the longs pay.

| Book | Funding carry per year |
|---|---|
| BTCUSDT | about 7.7% |
| ETHUSDT | about 9.7% |

The catch is the same as always: **fees eat the carry when funding is near zero**. The
edge is small, and the trade only pays when funding is positive and clearly above the cost
of rolling the position.

## 4. The honesty clause

> A Sharpe of 0.5 needs about 17 years of daily data for one 95% test, so short runs prove
> nothing. No edge is claimed anywhere in this repository.

Every result below is a measurement on one sample, not a promise.

---

# Rebuild on this repository's data

Run `python3 bot/backtest/fetch_data.py` and then `python3 bot/backtest/walkforward.py`.

Data: eleven ETFs (SPY, QQQ, IWM, DIA, EEM, EFA, GLD, TLT, XLE, XLK, XLB) from Yahoo
Finance, each entering the universe when it lists, 1993-01 to 2026-12. BTCUSDT and ETHUSDT
spot and funding from the Binance public dumps, 2020-01 to 2026-11.

| Book | CAGR | Sharpe | Max DD | t | Spec |
|---|---|---|---|---|---|
| Momentum, 12-1 top 3, 200-day filter, TLT when SPY is below its average | 9.5% | 0.67 | −31.5% | 3.81 | 11.1% / 0.67 / −31.9% / 3.82 |
| SPY buy and hold, same window | 10.5% | 0.62 | −55.2% | 3.58 | 9.5% / 0.65 / −46.4% |

| Book | Gross per year | Net per year | Spec net |
|---|---|---|---|
| BTCUSDT carry | 11.6% | 7.6% | 7.7% |
| ETHUSDT carry | 13.6% | 9.7% | 9.7% |

Carry fees: 8 bp per leg, four legs per monthly roll, about 3.8% a year. Break-even daily
funding is 0.0107%, about 0.32% a month. In this sample, 727 of 2,525 BTC days and 690 of
2,525 ETH days had funding below that line.

## The verdict the rebuild supports

- **Funding carry reproduces almost exactly.** 7.6% against 7.7% on BTC, 9.7% against 9.7%
  on ETH, before the carry is cut by fees in flat-funding periods.
- **Momentum reproduces on risk, not on return.** Sharpe 0.67, drawdown −31.5% and t 3.81
  match the earlier 0.67, −31.9% and 3.82. The CAGR is lower, 9.5% against 11.1%, and it
  does not beat SPY's 10.5% buy and hold. Momentum cut the worst drawdown by 24 percentage
  points and added 0.05 of Sharpe. That is a survival, not a victory. No edge is claimed.
- **The 1-minute verdict is arithmetic, and it is not tested again here.** 24 bp of round
  trip against an 8.4 bp typical minute is a losing trade at any skill level.

## What the rebuild could not reproduce

1. **Momentum CAGR, 9.5% against 11.1%.** Three of the four statistics match to the second
   decimal; the return does not. The earlier build's data source, start date and price
   basis are not recorded anywhere this repository can see. With SPY buy and hold at 10.5%
   here against 9.5% there, the difference looks like a data-window difference, not a rule
   difference, but that is an inference, not a measurement.
2. **SPY's drawdown, −55.2% here against −46.4%.** Same cause: the 2008 peak-to-trough is
   about −55% on dividend-adjusted daily closes. A monthly-close or price-only series
   softens it.
3. **The −11.4 bp figure does not follow from 8.4 − 24**, which is −15.6. It implies an
   average absolute move of about 12.6 bp, with 8.4 bp as the typical (median) minute. Both
   computations are negative; the numbers are recorded as they came.
4. **The earlier build's funding window is unknown.** Binance's public funding dumps in
   this repository start at 2020-01-01; the 2019 files are missing. A longer window would
   include the high-funding 2019-2021 period and raise the gross number.
