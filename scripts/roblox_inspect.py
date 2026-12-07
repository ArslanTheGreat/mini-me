#!/usr/bin/env python3
"""Inspect the published Roblox place through Open Cloud Luau Execution.

    python3 scripts/roblox_inspect.py
    python3 scripts/roblox_inspect.py --version 13
    python3 scripts/roblox_inspect.py --script /tmp/probe.luau --json

The default script (`scripts/roblox/diagnose.luau`) reports the static Workspace, the scripts
that were actually uploaded, and then tries to boot the server entry point inside the task. It
returns evidence, not a claim: if a permission is missing or the task fails, the exit code and
message say so.

The API key needs the Luau Execution write and read scopes; publishing alone is not enough.
Exit codes: 0 complete, 1 failed/unavailable, 2 usage.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

from lib import env, luau_cloud  # noqa: E402

DEFAULT_SCRIPT = ROOT / "scripts" / "roblox" / "diagnose.luau"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="roblox_inspect", description="Run Luau in the published place and print evidence"
    )
    parser.add_argument(
        "--script", type=Path, default=DEFAULT_SCRIPT, help="Luau file to run in the place"
    )
    parser.add_argument("--version", help="specific place version (default: current published)")
    parser.add_argument("--timeout", type=int, default=180, help="task timeout in seconds")
    parser.add_argument("--poll", type=float, default=2.0, help="seconds between polls")
    parser.add_argument("--json", action="store_true", help="print one JSON object")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        script = args.script.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"error: cannot read script {args.script}: {exc}", file=sys.stderr)
        return 2

    env.load()
    try:
        result = luau_cloud.run(
            script, version=args.version, timeout=args.timeout, poll=args.poll
        )
    except luau_cloud.LuauError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(
            json.dumps(
                {
                    "state": result.state,
                    "ok": result.ok,
                    "error": result.error,
                    "results": result.results,
                    "logs": result.logs,
                },
                indent=2,
            )
        )
    else:
        print(luau_cloud.describe(result))
    return 0 if result.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
