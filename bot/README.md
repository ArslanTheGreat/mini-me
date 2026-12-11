# bot — the money side

Research, backtests and paper loops for a small systematic book. No exchange keys, no real
orders, no money at risk.

> **A Sharpe of 0.5 needs about 17 years of daily data for one 95% test, so short runs prove
> nothing. No edge is claimed here.**

## What is here

```
bot/
├── RESEARCH.md          the verdict carried from the earlier build, and this rebuild's numbers
├── backtest/
│   ├── fetch_data.py    cached ETF and Binance downloads (no key)
│   ├── lib.py           loading and statistics: CAGR, Sharpe, drawdown, t-stat
│   ├── strategies.py    ETF monthly momentum, funding carry
│   ├── walkforward.py   one calendar year at a time, plus the buy-and-hold comparison
│   ├── cache/           gitignored
│   └── results/         gitignored
└── live/
    ├── loop_momentum.py one paper book, $1,000
    ├── loop_carry.py    second paper book, $1,000, separate state and log
    ├── common.py        atomic state, file locks, log rows, data
    ├── supervisor.py    restarts a dead loop with backoff
    ├── start.sh         one command, refuses a second copy
    ├── paper-log.md     one row per book per day
    ├── systemd/         template unit for a machine that has systemd
    ├── crontab.example  template for a machine that has cron
    └── state/           gitignored
```

## Quick start

```bash
python3 -m pip install -r bot/requirements.txt   # backtest only; the loops use stdlib
python3 bot/backtest/fetch_data.py               # writes bot/backtest/cache/
python3 bot/backtest/walkforward.py              # writes bot/backtest/results/

cd bot/live && ./start.sh --detach               # paper loops
tail -f paper-log.md                             # their daily rows
touch state/STOP                                 # stop them
```

## The verdict

- **1-minute crypto trading:** 24 bp round trip against 8.4 bp of typical movement, −11.4 bp
  net per trade. Dead on cost. Not implemented.
- **ETF monthly momentum:** survived, Sharpe 0.67, CAGR 11.1%, drawdown −31.9%, t 3.82
  against SPY's 9.5% / 0.65 / −46.4%. This rebuild gets Sharpe 0.67, drawdown −31.5% and
  t 3.81, but 9.5% CAGR, below SPY's 10.5%. The risk story reproduces; the return story
  does not.
- **Funding carry:** survived, about 7.7% a year on BTC and 9.7% on ETH, until fees eat it
  when funding is near zero. Rebuilt: 7.6% and 9.7%.

Details, the exact runs and the four things that did not reproduce are in
[RESEARCH.md](RESEARCH.md). How to run and read the paper loops, with the restart proof, is
in [live/README.md](live/README.md).
