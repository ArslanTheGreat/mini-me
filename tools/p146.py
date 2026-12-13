#!/usr/bin/env python3
"""Pass 146: make the two new modules in the place, then push every file this pass touched.

The bridge needs the leaf script to exist before it can write a Source, so OreNodes and TalkBox are made
first as empty ModuleScripts. Nothing else in the place is touched: no part, no model, no folder.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import beta_push  # noqa: E402

SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SERVER = "ServerScriptService.BetaServer"
CLIENT = "StarterPlayer.StarterPlayerScripts.BetaClient"

MAKE = [
    (SERVER, "OreNodes"),
    (SERVER, "NpcTalk"),
    (CLIENT, "TalkBox"),
]

FILES = [
    ("shared/GradeLabel.luau", "ReplicatedStorage.Shared.GradeLabel"),
    ("shared/HudLayout.luau", "ReplicatedStorage.Shared.HudLayout"),
    ("server/CreatureLife.luau", f"{SERVER}.CreatureLife"),
    ("server/PhysicalMining.luau", f"{SERVER}.PhysicalMining"),
    ("server/OreNodes.luau", f"{SERVER}.OreNodes"),
    ("server/NpcTalk.luau", f"{SERVER}.NpcTalk"),
    ("server/VillageCavern.luau", f"{SERVER}.VillageCavern"),
    ("client/TalkBox.luau", f"{CLIENT}.TalkBox"),
    ("client/BetaClientLink.luau", f"{CLIENT}.BetaClientLink"),
]


def make_all() -> int:
    bad = 0
    for parent_path, name in MAKE:
        head, tail = parent_path.split(".", 1)
        code = f'''
local head = game:GetService("{head}")
local parent = head:FindFirstChild("{tail.split(".")[-1]}", true)
if not parent then return "MISSING PARENT {parent_path}" end
local s = parent:FindFirstChild("{name}")
if s then return "HAVE " .. s:GetFullName() end
local made = Instance.new("ModuleScript")
made.Name = "{name}"
made.Source = "return {{}}"
made.Parent = parent
return "MADE " .. made:GetFullName()
'''
        answer = beta_push.text(code)
        print(f"{parent_path}.{name}: {answer}")
        if not answer.startswith(("HAVE", "MADE")):
            bad += 1
    return bad


def main() -> int:
    bad = make_all()
    for rel, place in FILES:
        source = (SRC / rel).read_text(encoding="utf-8")
        try:
            answer = beta_push.push(place, source)
        except Exception as exc:  # noqa: BLE001
            answer = "ERROR " + str(exc)
        print(f"{place}: {answer}")
        if not answer.startswith("OK"):
            bad += 1
    print(f"pass 146: {len(FILES) - bad} of {len(FILES)} pushed" if bad == 0 else f"pass 146: {bad} failures")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
