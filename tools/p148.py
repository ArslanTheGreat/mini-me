#!/usr/bin/env python3
"""Pass 148: make the five leaves if they are missing, then push the ultimate and the cinematic.

Nothing else is pushed on purpose: `GirlCards` and `VillageCavern` in the place are newer than the repo
(their source differs from `src`), so pushing the repo copy would revert a change this pass did not make.
The charge reads `Cards_bond_<id>`, and `UltimateBoot` starts the carrier, so neither file needs to move.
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

LEAVES = [
    ("ReplicatedStorage.Shared.Ultimate", "ModuleScript"),
    (f"{SERVER}.GirlUltimate", "ModuleScript"),
    (f"{SERVER}.UltimateBoot", "Script"),
    (f"{CLIENT}.UltimateCinema", "ModuleScript"),
    (f"{CLIENT}.UltimateBar", "LocalScript"),
]

FILES = [
    ("shared/Ultimate.luau", "ReplicatedStorage.Shared.Ultimate"),
    ("server/GirlUltimate.luau", f"{SERVER}.GirlUltimate"),
    ("server/UltimateBoot.luau", f"{SERVER}.UltimateBoot"),
    ("client/UltimateCinema.luau", f"{CLIENT}.UltimateCinema"),
    ("client/UltimateBar.luau", f"{CLIENT}.UltimateBar"),
]

MAKE = '''
local path, className = "__PATH__", "__CLASS__"
local node = game
for part in string.gmatch(path, "[^%.]+") do
	local nextNode = node:FindFirstChild(part)
	if not nextNode then
		if node == game then return "MISSING " .. part end
		nextNode = Instance.new("Folder")
		nextNode.Name = part
		nextNode.Parent = node
	end
	node = nextNode
end
if node.ClassName == className then return "HAVE " .. node:GetFullName() end
local made = Instance.new(className)
made.Name = node.Name
local parent = node.Parent
node:Destroy()
made.Parent = parent
return "MADE " .. made:GetFullName() .. " as " .. className
'''


def main() -> int:
    bad = 0
    for path, klass in LEAVES:
        try:
            answer = beta_push.text(MAKE.replace("__PATH__", path).replace("__CLASS__", klass))
        except Exception as exc:  # noqa: BLE001
            answer = "ERROR " + str(exc)
        print(f"{path}: {answer}")
        if not answer.startswith(("HAVE", "MADE")):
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
    print(f"pass 148: {len(FILES) - bad} of {len(FILES)} pushed" if bad == 0 else f"pass 148: {bad} failures")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
