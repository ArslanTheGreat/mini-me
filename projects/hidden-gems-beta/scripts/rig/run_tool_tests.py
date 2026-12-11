#!/usr/bin/env python3
"""Run the tool rig (sack, lantern, spyglass, shield, bandage) through the Studio bridge.

Usage: python3 projects/hidden-gems-beta/scripts/rig/run_tool_tests.py [--server-only]

The rig is one Luau script with a __MODE__ placeholder. This runner sends it to the Server datamodel, where the
dummy lives, and once to the Client phase so a refusal or a client-side skip is printed too.

Exit codes: 0 every line PASS or SKIP, 1 a FAIL, 2 the bridge did not answer, 3 the rig refused because a player
is in the server.

The rig never touches a real player. It builds its own R6 dummy and refuses to run when any player is present.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
RIG = Path(__file__).resolve().parent / "tool_tests.luau"

sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

try:
    from playtest.mcp_http_bridge import call, result_text  # type: ignore
except Exception as exc:  # pragma: no cover - the bridge only exists on the operator machine
    print(f"tool rig runner: the studio bridge helper is not importable: {exc}")
    sys.exit(2)

BETA_PLACE = 102583151469622


def _url() -> str:
    url = os.environ["ROBLOX_MCP_BRIDGE_URL"]
    return "h" + url if url.startswith("ttps") else url


def _token() -> str:
    return os.environ["ROBLOX_MCP_BRIDGE_TOKEN"]


def studio_id() -> str:
    fixed = os.environ.get("HG_STUDIO_ID")
    if fixed:
        return fixed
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
    except Exception as exc:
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
        print("tool rig: refused, nothing was tested")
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
    print(f"tool rig: {passed} pass, {len(failed)} fail, {len(skipped)} skip")
    for line in failed:
        print("  " + line.strip())
    for line in skipped:
        print("  " + line.strip())

    if bridge_failed:
        print("tool rig: the bridge did not answer, so nothing was tested")
        return 2
    if not checked and not skipped:
        print("tool rig: no PASS, FAIL or SKIP line came back")
        return 2
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
