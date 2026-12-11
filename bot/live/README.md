# Paper loops

Two independent paper books, $1,000 each, on real market data. No exchange account, no
API key, no money at risk. They run here so the rules can be watched day by day.

| Book | Script | What it does | Benchmark |
|---|---|---|---|
| Momentum | `loop_momentum.py` | Ranks 11 ETFs by 12-1 momentum, holds the top 3 above their 200-day average, TLT when SPY is below its average. Rebalances on the first session of each month. | SPY |
| Funding carry | `loop_carry.py` | Long spot, short perp on BTCUSDT and ETHUSDT. Collects funding, pays 8 bp per leg on a monthly roll. | BTC |

> **A Sharpe of 0.5 needs about 17 years of daily data for one 95% test, so a short run
> proves nothing. No edge is claimed here.**

## Start, stop, read

```bash
cd bot/live
./start.sh              # both loops under the supervisor, in the foreground
./start.sh --detach     # same, in the background; output goes to state/supervisor.out
```

`start.sh` refuses a second copy while the first is alive. A second run prints
`paper loops are already running: state/start.lock is held` and exits 1.

```bash
touch state/STOP        # ask the supervisor and both loops to stop
```

Ctrl-C does the same in the foreground. The supervisor terminates the children and exits.

Read it:

- `paper-log.md` — one row per book per day: equity, day change, trade count, and the
  benchmark's close and day change.
- `state/momentum.log`, `state/carry.log` — every step with a UTC timestamp.
- `state/momentum_state.json`, `state/carry_state.json` — equity, day cursor, positions,
  order ids.
- `state/supervisor.log` — starts, restarts, exit codes, downtime.

Nothing in `state/` is committed. `paper-log.md` is.

## How it behaves

- **One tick per 60 s.** Each tick advances at most one day. Set `PAPER_STEP_SECONDS` to
  change the tick.
- **Atomic state.** Each step writes a temp file, fsyncs it, then renames it. A crash
  leaves the previous state intact.
- **Resume, never restart.** The state file holds `cursor`, the last processed day. A
  restarted loop resumes at the next day.
- **No repeated orders.** Every order has an id, `date:symbol:side`, kept in the state
  file. A replayed day cannot send it twice. The log also refuses a second row for the
  same book and day.
- **Backfill window.** `PAPER_START` and `PAPER_UNTIL` set the days to process. With no
  values the loops start today and follow the calendar.
- **Supervisor.** Checks each child every second. On exit it logs the exit code, downtime,
  restart number and new pid, waits 1 s, 2 s, 4 s ... up to 60 s, and starts it again. A
  child that stayed up five minutes gets the backoff reset to 1 s.
- **Two copies are impossible.** `start.sh` holds `state/start.lock`, and each loop holds
  `state/<name>.lock`.

The machine has no cron and no systemd, so `start.sh` is the supported path. For a machine
that has them, `systemd/paper-loops.service` and `crontab.example` are templates: the unit
file is commented out and the crontab starts the supervisor once at reboot.

## Proof, from a real run

The window below was backfilled 2026-10-01 to 2026-11-30 with a 0.6 s tick, so both books
would finish in under a minute. The defaults are 60 s and today.

```
$ export PAPER_START=2026-10-01 PAPER_UNTIL=2026-11-30 PAPER_STEP_SECONDS=0.6
$ ./start.sh --detach
paper loops started in the background, supervisor pid 17945
$ ./start.sh --detach
paper loops are already running: state/start.lock is held
refused, exit=1
```

The momentum loop was killed with signal 9 while it was working through the window:

```
--- saved before kill ---
cursor 2026-10-15 equity 991.04 orders 3
kill -9 17948
--- supervisor ---
2026-12-11T17:02:23Z supervisor: restart=1 loop=momentum exit=-9 (shell 137) downtime=1.0s backoff=1s new_pid=17971
--- loop ---
2026-12-11T17:02:24Z momentum: resume at day 2026-10-15, equity 991.04
cursor after restart 2026-10-23
```

The loop resumed at the day it had saved, not at 2026-10-01, and the order ids in its state
file were untouched, so the three orders it had already sent were not sent again.

Both books then finished the window, the supervisor was stopped, and `start.sh` was run a
second time:

```
--- final ---
momentum: equity 899.10 days 42 trades 5 cursor 2026-11-30
carry: equity 1000.89 days 61 trades 4 cursor 2026-11-30
--- running ---
none
--- hashes before ---
39fb528cac7375afb6437e075be1e55c  state/momentum_state.json
bea5d68c13dc5435389e98517a43dbdd  state/carry_state.json
aca765bc85b671ecc6950c2d24486ca5  paper-log.md
--- start again ---
paper loops started in the background, supervisor pid 18636
--- hashes after ---
39fb528cac7375afb6437e075be1e55c  state/momentum_state.json
bea5d68c13dc5435389e98517a43dbdd  state/carry_state.json
aca765bc85b671ecc6950c2d24486ca5  paper-log.md
--- diff ---
diff exit=0 (empty above means identical)
```

The second run found both books at their last day, so it processed no day and wrote no
order. The state files and `paper-log.md` are byte-identical; `paper-log.md` still has 114
lines, 42 momentum rows and 61 carry rows plus the header.

That is the resume proof, not a result. Two months of paper says nothing about an edge.
