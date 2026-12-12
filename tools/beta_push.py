#!/usr/bin/env python3
"""Push repo Luau files into the open BETA place, then report what landed.

Each entry is repo path -> place path (dot separated, from game).
Source is set with a level-2 long string; a file with ]] inside uses more = signs.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import os  # noqa: E402

from playtest.mcp_http_bridge import call as raw_call, result_text  # noqa: E402

SID = os.environ.get("ROBLOX_MCP_STUDIO_ID") or "ad08a4a4-b86f-4ad8-9203-de108bdc0a36"
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"

SERVER = "ServerScriptService.BetaServer"
CLIENT = "StarterPlayer.StarterPlayerScripts.BetaClient"
SHARED = "ReplicatedStorage.Shared"

FILES = [
    ("shared/HudLayout.luau", f"{SHARED}.HudLayout"),
    ("server/Shop.luau", f"{SERVER}.Shop"),
    ("server/ToolOwn.luau", f"{SERVER}.ToolOwn"),
    ("server/PhysicalMining.luau", f"{SERVER}.PhysicalMining"),
    ("server/CuttingHouse.luau", f"{SERVER}.CuttingHouse"),
    ("server/GirlCards.luau", f"{SERVER}.GirlCards"),
    ("client/HudButtons.luau", f"{CLIENT}.HudButtons"),
    ("client/GuidanceHud.luau", f"{CLIENT}.GuidanceHud"),
    ("client/VillageSnipeHud.luau", f"{CLIENT}.VillageSnipeHud"),
    ("client/BagClient.luau", f"{CLIENT}.BagClient"),
    ("client/BetaClientLink.luau", f"{CLIENT}.BetaClientLink"),
    ("client/MineLifeClient.luau", f"{CLIENT}.MineLifeClient"),
    ("client/PlayerMoves.luau", f"{CLIENT}.PlayerMoves"),
    ("server/Hoverboard.luau", f"{SERVER}.Hoverboard"),
    ("server/Save.luau", f"{SERVER}.Save"),
    ("server/VillageCavern.luau", f"{SERVER}.VillageCavern"),
    ("shared/Config.luau", f"{SHARED}.Config"),
    ("shared/PickaxeSwing.luau", f"{SHARED}.PickaxeSwing"),
    ("client/GirlCardsClient.luau", f"{CLIENT}.GirlCardsClient"),
]


def text(code: str, datamodel: str = "Edit", timeout: float = 120.0) -> str:
    result = raw_call(
        os.environ["ROBLOX_MCP_BRIDGE_URL"],
        os.environ["ROBLOX_MCP_BRIDGE_TOKEN"],
        timeout,
        "execute_luau",
        code=code,
        datamodel_type=datamodel,
        studio_id=SID,
    )
    return result_text(result)


def push(place_path: str, source: str, datamodel: str = "Edit") -> str:
    segments = place_path.split(".")
    # the closer must not appear in the file, or the string ends early. Start at level 1 (']]').
    level = 1
    while ("]" + "=" * level + "]") in source:
        level += 1
    body = "[" + "=" * level + "["
    tail = "]" + "=" * level + "]"
    walk = "\n".join(
        f'local n{index} = n{index - 1}:FindFirstChild("{seg}", true)'
        for index, seg in enumerate(segments[1 : len(segments) - 1], start=1)
    )
    first = segments[0]
    count = len(source.splitlines())
    script = f'''local n0 = game:GetService("{first}")
{walk}
local target = n{len(segments) - 2}
if not target then return "MISSING " .. "{place_path}" end
local s = target:FindFirstChild("{segments[-1]}", true)
if not s then return "MISSING-LEAF " .. "{place_path}" end
s.Source = {body}
{source}
{tail}
return string.format("OK %s %d lines", s:GetFullName(), {count})
'''
    return text(script, datamodel)


def main() -> int:
    names = sys.argv[1:]
    bad = 0
    tried = 0
    for rel, place in FILES:
        if names and not any(name in place for name in names):
            continue
        tried += 1
        source = (SRC / rel).read_text(encoding="utf-8")
        try:
            answer = push(place, source)
        except Exception as exc:  # noqa: BLE001
            answer = "ERROR " + str(exc)
        print(f"{place}: {answer}")
        if not answer.startswith("OK"):
            bad += 1
    print(f"pushed {tried - bad} of {tried}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
