#!/usr/bin/env python3
"""Pass 147: make the SeamWalk module if it is missing, then push every file this pass touched."""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

import beta_push  # noqa: E402

SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SERVER = "ServerScriptService.BetaServer"
CLIENT = "StarterPlayer.StarterPlayerScripts.BetaClient"

FILES = [
    ("server/SeamWalk.luau", f"{SERVER}.SeamWalk"),
    ("server/CreatureLife.luau", f"{SERVER}.CreatureLife"),
    ("server/NpcTalk.luau", f"{SERVER}.NpcTalk"),
    ("shared/HudLayout.luau", "ReplicatedStorage.Shared.HudLayout"),
    ("client/TalkBox.luau", f"{CLIENT}.TalkBox"),
]


def main() -> int:
    bad = 0
    made = beta_push.text('''
local folder = game:GetService("ServerScriptService"):FindFirstChild("BetaServer", true)
if not folder then return "MISSING BetaServer" end
local s = folder:FindFirstChild("SeamWalk")
if s then return "HAVE " .. s:GetFullName() end
local m = Instance.new("ModuleScript")
m.Name = "SeamWalk"
m.Source = "return {}"
m.Parent = folder
return "MADE " .. m:GetFullName()
''')
    print(f"{SERVER}.SeamWalk: {made}")
    if not made.startswith(("HAVE", "MADE")):
        bad += 1
    for rel, place in FILES:
        source = (SRC / rel).read_text(encoding="utf-8")
        try:
            answer = beta_push.push(place, source)
        except Exception as exc:  # noqa: BLE001
            answer = "ERROR " + str(exc)
        print(f"{place}: {answer}")
        if not answer.startswith("OK"):
            bad += 1
    print(f"pass 147: {len(FILES) - bad} of {len(FILES)} pushed" if bad == 0 else f"pass 147: {bad} failures")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
