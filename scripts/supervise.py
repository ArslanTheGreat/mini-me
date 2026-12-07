#!/usr/bin/env python3
"""Supervisor (plan §2): keep a long-running command alive with a heartbeat.

    python3 scripts/supervise.py --heartbeat state/heartbeat.json -- \\
        python3 scripts/dashboard.py --port 8787

Restarts the child with capped exponential backoff, writes `state/heartbeat.json` so a
stalled process is visible, and journals every restart. SIGINT/SIGTERM stop the child and
exit cleanly. For a terminal-detached session use `scripts/lead-hq.sh` (tmux).
"""

from __future__ import annotations

import argparse
import json
import signal
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import journal  # noqa: E402

STOP: dict[str, bool] = {"flag": False}


def _stop(signum: int, _frame: Any) -> None:
    STOP["flag"] = True


def _write_heartbeat(path: Path, state: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(state, indent=2) + "\n", encoding="utf-8")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="supervise", description="Restart + heartbeat wrapper")
    parser.add_argument("--heartbeat", default="state/heartbeat.json")
    parser.add_argument("--backoff-max", type=float, default=60.0)
    parser.add_argument("--max-restarts", type=int, default=0, help="0 = restart forever")
    parser.add_argument("--db", help="override ledger database path")
    parser.add_argument("--md", help="override Markdown mirror path")
    parser.add_argument("command", nargs=argparse.REMAINDER)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    command = [part for part in args.command if part != "--"]
    if not command:
        print("usage: supervise.py [options] -- <command> [args...]", file=sys.stderr)
        return 2

    signal.signal(signal.SIGINT, _stop)
    signal.signal(signal.SIGTERM, _stop)

    heartbeat = Path(args.heartbeat)
    if not heartbeat.is_absolute():
        heartbeat = ROOT / heartbeat
    restarts = 0
    backoff = 1.0

    while True:
        started = time.time()
        try:
            child = subprocess.Popen(command, cwd=ROOT)
        except FileNotFoundError:
            journal.log_event(
                "supervisor_error",
                f"command not found: {command[0]}",
                actor="supervisor",
                db_path=args.db,
                md_path=args.md,
            )
            return 2

        last_beat = 0.0
        while child.poll() is None:
            if STOP["flag"]:
                child.terminate()
                try:
                    child.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    child.kill()
                break
            now = time.time()
            if now - last_beat >= 5:
                _write_heartbeat(
                    heartbeat,
                    {
                        "ts": journal.utc_now(),
                        "state": "running",
                        "pid": child.pid,
                        "restarts": restarts,
                        "uptime_s": round(now - started, 1),
                        "command": command,
                    },
                )
                last_beat = now
            time.sleep(1.0)

        code = child.returncode
        _write_heartbeat(
            heartbeat,
            {
                "ts": journal.utc_now(),
                "state": "exited" if not STOP["flag"] else "stopped",
                "pid": child.pid,
                "restarts": restarts,
                "uptime_s": round(time.time() - started, 1),
                "exit_code": code,
                "command": command,
            },
        )
        if STOP["flag"]:
            journal.log_event(
                "supervisor_stop",
                f"stopped {command[0]} after {restarts} restart(s)",
                actor="supervisor",
                db_path=args.db,
                md_path=args.md,
            )
            return 0

        if args.max_restarts and restarts >= args.max_restarts:
            journal.log_event(
                "supervisor_give_up",
                f"{command[0]} exited {code}; restart limit ({args.max_restarts}) reached",
                actor="supervisor",
                db_path=args.db,
                md_path=args.md,
            )
            return code or 1

        restarts += 1
        journal.log_event(
            "supervisor_restart",
            f"{command[0]} exited {code}; restart #{restarts} in {backoff:.0f}s",
            actor="supervisor",
            db_path=args.db,
            md_path=args.md,
        )
        deadline = time.time() + backoff
        while time.time() < deadline and not STOP["flag"]:
            time.sleep(0.2)
        backoff = min(args.backoff_max, max(1.0, backoff * 2))


if __name__ == "__main__":
    raise SystemExit(main())
