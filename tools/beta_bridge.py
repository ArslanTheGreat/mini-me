#!/usr/bin/env python3
"""Tiny helper for driving the open BETA Studio window through the MCP bridge.

Usage:
    python3 tools/beta_bridge.py tools
    python3 tools/beta_bridge.py luau --dm Server --code-file /tmp/x.luau
    python3 tools/beta_bridge.py luau --dm Client --code 'return 1'
    python3 tools/beta_bridge.py play --start
    python3 tools/beta_bridge.py play --stop
    python3 tools/beta_bridge.py save
    python3 tools/beta_bridge.py console
    python3 tools/beta_bridge.py click --x 1200 --y 980
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

from playtest.mcp_http_bridge import call as raw_call, result_text  # noqa: E402

SID = os.environ.get("ROBLOX_MCP_STUDIO_ID", "") or "ad08a4a4-b86f-4ad8-9203-de108bdc0a36"

# The one place these tools may change. A local copy opened from a file reports PlaceId 0.
EXPECTED_PLACE_ID = "102583151469622"
EXPECTED_GAME_ID = "10783977372"
ALLOW_NON_BETA = False
_IDENTITY: dict[str, tuple[str, str, str]] = {}


class CloudPlaceRefused(RuntimeError):
    """The open Studio window is not the BETA cloud place, so the write did not run."""


def url() -> str:
    return os.environ["ROBLOX_MCP_BRIDGE_URL"]


def token() -> str:
    return os.environ["ROBLOX_MCP_BRIDGE_TOKEN"]


def reset_identity() -> None:
    _IDENTITY.clear()


def _identity(studio_id: str = "") -> tuple[str, str, str]:
    """Read one Studio window's ids once per process and cache them by studio id."""
    sid = studio_id or SID
    if sid in _IDENTITY:
        return _IDENTITY[sid]
    code = 'return string.format("%s|%s|%s", tostring(game.PlaceId), tostring(game.GameId), tostring(game.Name))'
    try:
        answer = result_text(raw_call(url(), token(), 60, "execute_luau", studio_id=sid,
                                      code=code, datamodel_type="Edit"))
    except Exception as error:  # noqa: BLE001 - a failed read is a refusal, not a crash
        _IDENTITY[sid] = ("?", "?", "could not read: " + str(error)[:120])
        return _IDENTITY[sid]
    parts = answer.strip().split("|", 2)
    while len(parts) < 3:
        parts.append("?")
    _IDENTITY[sid] = (parts[0].strip(), parts[1].strip(), parts[2].strip())
    return _IDENTITY[sid]


def allow_non_beta(reason: str) -> None:
    """The only bypass. It is loud, and it is never allowed for BETA."""
    global ALLOW_NON_BETA
    ALLOW_NON_BETA = True
    print(f"[beta_bridge] WARNING: cloud-place guard bypassed: {reason}. This is not allowed for BETA.")


def assert_cloud_place(studio_id: str = "") -> bool:
    """Refuse a write unless the selected Studio window is the BETA cloud place."""
    place, game_id, name = _identity(studio_id)
    seen = studio_id or SID
    if ALLOW_NON_BETA:
        print(f"[beta_bridge] WARNING: cloud-place guard bypassed: StudioId={seen} PlaceId={place} GameId={game_id} Name={name}; this is not allowed for BETA.")
        return True
    if place == EXPECTED_PLACE_ID and game_id == EXPECTED_GAME_ID:
        return True
    print(f"[beta_bridge] REFUSED: cloud-place guard saw StudioId={seen} PlaceId={place} GameId={game_id} Name={name}; this is not BETA (PlaceId {EXPECTED_PLACE_ID}, GameId {EXPECTED_GAME_ID}). No write was made.")
    return False


def _is_write(tool: str, arguments: dict) -> bool:
    """True only for the two calls that can change the saved place."""
    if tool == "save_place":
        return True
    if tool == "execute_luau":
        datamodel = str(arguments.get("datamodel_type") or "Edit").strip().lower()
        return datamodel == "edit"
    return False


def call(tool: str, timeout: float = 120.0, **arguments):
    arguments.setdefault("studio_id", SID)
    if _is_write(tool, arguments):
        if not assert_cloud_place(str(arguments.get("studio_id") or SID)):
            raise CloudPlaceRefused("cloud-place guard refused the write")
    return raw_call(url(), token(), timeout, tool, **arguments)


def text(tool: str, timeout: float = 120.0, **arguments) -> str:
    return result_text(call(tool, timeout, **arguments))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("action")
    ap.add_argument("--dm", default="Server", choices=["Server", "Client", "Edit"])
    ap.add_argument("--code", default="")
    ap.add_argument("--code-file", default="")
    ap.add_argument("--start", action="store_true")
    ap.add_argument("--stop", action="store_true")
    ap.add_argument("--x", type=int, default=0)
    ap.add_argument("--y", type=int, default=0)
    ap.add_argument("--timeout", type=float, default=120.0)
    ap.add_argument("--allow-non-beta", action="store_true",
                    help="bypass the cloud-place guard with a loud warning; never for BETA")
    args = ap.parse_args()
    if args.allow_non_beta:
        allow_non_beta("--allow-non-beta on beta_bridge")

    if args.action == "tools":
        sys.path.insert(0, str(ROOT / "scripts" / "playtest"))
        from playtest.mcp_http_bridge import rpc, tool_names

        listing = rpc(url(), token(), "tools/list", {}, 60)
        names = tool_names(listing)
        print(len(names), "tools")
        for tool in listing.get("tools") or []:
            print(" -", tool.get("name"), json.dumps(tool.get("inputSchema") or {})[:400])
        return 0
    if args.action == "luau":
        code = args.code
        if args.code_file:
            code = Path(args.code_file).read_text(encoding="utf-8")
        print(text("execute_luau", args.timeout, code=code, datamodel_type=args.dm))
        return 0
    if args.action == "play":
        print(text("start_stop_play", 180, is_start=bool(args.start) and not args.stop))
        return 0
    if args.action == "save":
        print(text("save_place", 300))
        return 0
    if args.action == "console":
        out = text("get_console_output", 60)
        print(out[-6000:])
        return 0
    if args.action == "click":
        print(
            text(
                "user_mouse_input",
                60,
                actions=[
                    {"action": "moveTo", "x": args.x, "y": args.y},
                    {"action": "mouseButtonClick", "mouse_button": "left"},
                ],
                datamodel_type="Client",
            )
        )
        return 0
    print("unknown action", args.action, file=sys.stderr)
    return 2


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except CloudPlaceRefused:
        raise SystemExit(2)
