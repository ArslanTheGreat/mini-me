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


def url() -> str:
    return os.environ["ROBLOX_MCP_BRIDGE_URL"]


def token() -> str:
    return os.environ["ROBLOX_MCP_BRIDGE_TOKEN"]


def call(tool: str, timeout: float = 120.0, **arguments):
    arguments.setdefault("studio_id", SID)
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
    args = ap.parse_args()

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
    raise SystemExit(main())
