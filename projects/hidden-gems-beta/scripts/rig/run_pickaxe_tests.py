#!/usr/bin/env python3
"""Run the pickaxe swing rig through the Studio bridge and print the six results.

Usage: python3 projects/hidden-gems-beta/scripts/rig/run_pickaxe_tests.py [--server-only]

The rig file is one Luau script with a __MODE__ placeholder. This runner sends it twice: once to the Server
datamodel (tests 1, 2, 3, 5, 6) and once to the Client datamodel (test 4, the tap path). Exit code 0 only when
every result line says PASS. Play must be running; an Edit-mode Studio answers "Server datamodel is not
available in Edit mode" and the runner prints that and exits 2.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
RIG = Path(__file__).resolve().parent / "pickaxe_tests.luau"

sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

try:
    import os

    from playtest.mcp_http_bridge import call, result_text  # type: ignore
except Exception as exc:  # pragma: no cover - the bridge is only there on the operator machine
    print(f"rig runner: the studio bridge helper is not importable: {exc}")
    sys.exit(2)

BETA_PLACE = 102583151469622


def _url() -> str:
    u = os.environ["ROBLOX_MCP_BRIDGE_URL"]
    return "h" + u if u.startswith("ttps") else u


def _token() -> str:
    return os.environ["ROBLOX_MCP_BRIDGE_TOKEN"]


def studio_id() -> str:
    """Use HG_STUDIO_ID when set, else the connected Studio on the BETA place, else the first one."""
    fixed = os.environ.get("HG_STUDIO_ID")
    if fixed:
        return fixed
    import json

    raw = result_text(call(_url(), _token(), 40, "list_roblox_studios"))
    studios = json.loads(raw).get("studios", [])
    live = [s for s in studios if str(s.get("state", "")).find("Available DataModels") >= 0]
    for s in live:
        if s.get("placeId") == BETA_PLACE:
            return s["id"]
    if live:
        return live[0]["id"]
    raise RuntimeError("no connected Roblox Studio; open the BETA place and press Play")


def run(code: str, datamodel: str = "Server", timeout: int = 240) -> str:
    return result_text(call(_url(), _token(), timeout, "execute_luau",
                            studio_id=studio_id(), datamodel_type=datamodel, code=code))


def phase(mode: str) -> tuple[str, list[str]]:
    code = RIG.read_text(encoding="utf-8").replace("__MODE__", mode)
    try:
        text = run(code, datamodel=mode, timeout=240)
    except Exception as exc:  # the bridge raises on a failed call
        return "", [f"bridge error in the {mode} phase: {str(exc)[-300:]}"]
    lines = [line for line in str(text).splitlines() if line.strip()]
    return "\n".join(lines), lines


def main() -> int:
    server_only = "--server-only" in sys.argv
    modes = ["Server"] if server_only else ["Server", "Client"]

    results: list[str] = []
    bridge_failed = False
    for mode in modes:
        text, lines = phase(mode)
        print(f"--- {mode} phase ---")
        print(text or "(no output)")
        results.extend(lines)
        if any(line.startswith("bridge error") for line in lines) or not lines:
            bridge_failed = True

    refused = [line for line in results if "REFUSED:" in line]
    if refused:
        print()
        print("rig: refused, nothing was tested")
        for line in refused:
            print("  " + line.strip())
        return 3

    assert_line = re.compile(r"^\s*(PASS|FAIL)\b")
    skip_line = re.compile(r"^\s*SKIP\b")
    checked = [line for line in results if assert_line.match(line)]
    skipped = [line for line in results if skip_line.match(line)]
    passed = sum(1 for line in checked if assert_line.match(line).group(1) == "PASS")
    failed = [line for line in checked if assert_line.match(line).group(1) == "FAIL"]
    print()
    print(f"rig: {passed} pass, {len(failed)} fail, {len(skipped)} skip")
    for line in failed:
        print("  " + line.strip())
    for line in skipped:
        print("  " + line.strip())

    if bridge_failed:
        print("rig: the bridge did not answer, so nothing was tested")
        return 2
    if not checked and not skipped:
        print("rig: no PASS, FAIL or SKIP line came back")
        return 2
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
