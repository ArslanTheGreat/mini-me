#!/usr/bin/env python3
"""Keep both paper loops alive.

Checks each child every second. When a child exits, it logs the exit code, the downtime,
the restart number and the new pid, waits a backoff of 1 s, 2 s, 4 s ... up to 60 s, then
starts it again. A child that stays up for five minutes gets the backoff reset to 1 s.

Stop with `touch state/STOP` or Ctrl-C. The supervisor then terminates both children.
"""

from __future__ import annotations

import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import common as C

LOOPS = [("momentum", "loop_momentum.py"), ("carry", "loop_carry.py")]
MAX_BACKOFF = 60.0
HEALTHY_AFTER = 300.0


def write_pid() -> None:
    C.STATE.mkdir(parents=True, exist_ok=True)
    tmp = C.STATE / "supervisor.pid.tmp"
    tmp.write_text(str(os.getpid()) + "\n")
    os.replace(tmp, C.STATE / "supervisor.pid")


class Child:
    def __init__(self, name: str, script: str) -> None:
        self.name = name
        self.script = script
        self.proc: subprocess.Popen | None = None
        self.restarts = 0
        self.last_alive = time.monotonic()
        self.started = time.monotonic()
        self.out = (C.STATE / f"{name}.out").open("ab")

    def start(self, initial: bool = False) -> None:
        self.proc = subprocess.Popen(
            [sys.executable, str(C.LIVE / self.script)],
            cwd=str(C.LIVE), stdout=self.out, stderr=subprocess.STDOUT,
            env=os.environ.copy(),
        )
        self.started = time.monotonic()
        if initial:
            C.log("supervisor", f"start loop={self.name} pid={self.proc.pid}")

    def stop(self, timeout: float = 5.0) -> None:
        if self.proc and self.proc.poll() is None:
            self.proc.terminate()
            try:
                self.proc.wait(timeout=timeout)
            except subprocess.TimeoutExpired:
                self.proc.kill()
        self.out.close()


def main() -> int:
    C.STATE.mkdir(parents=True, exist_ok=True)
    write_pid()
    C.log("supervisor", f"start pid={os.getpid()} loops={','.join(n for n, _ in LOOPS)}")

    children = [Child(name, script) for name, script in LOOPS]
    for child in children:
        child.start(initial=True)

    stopping = False

    def request_stop(signum, _frame) -> None:
        nonlocal stopping
        C.log("supervisor", f"signal {signum}, stopping")
        stopping = True

    signal.signal(signal.SIGTERM, request_stop)
    signal.signal(signal.SIGINT, request_stop)

    while not stopping:
        if C.stop_requested():
            C.log("supervisor", "STOP file found")
            break
        for child in children:
            if child.proc and child.proc.poll() is None:
                child.last_alive = time.monotonic()
                continue
            code = child.proc.returncode if child.proc else None
            shell_code = code if code is None or code >= 0 else 128 - code
            dead_at = time.monotonic()
            downtime = max(0.0, dead_at - child.last_alive)
            if dead_at - child.started > HEALTHY_AFTER:
                child.restarts = 0  # it had been healthy; start the backoff at 1 s again
            child.restarts += 1
            backoff = min(MAX_BACKOFF, 2.0 ** (child.restarts - 1))
            time.sleep(backoff)
            if stopping or C.stop_requested():
                break
            child.start()
            C.log(
                "supervisor",
                f"restart={child.restarts} loop={child.name} exit={code} (shell {shell_code}) "
                f"downtime={downtime:.1f}s backoff={backoff:.0f}s new_pid={child.proc.pid}",
            )
        time.sleep(1.0)

    for child in children:
        child.stop()
    C.write_state("supervisor_shutdown", {"stopped_at": C.now_iso(),
                                          "restarts": {c.name: c.restarts for c in children}})
    C.log("supervisor", "exit")
    return 0


if __name__ == "__main__":
    sys.exit(main())
