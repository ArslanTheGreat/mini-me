#!/usr/bin/env python3
"""pass 139: push the cave light, the zone hold and the mine fixes into the open BETA place."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import beta_push  # noqa: E402

SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SHARED = "ReplicatedStorage.Shared"
SERVER = "ServerScriptService.BetaServer"
CLIENT = "StarterPlayer.StarterPlayerScripts.BetaClient"

FILES = [
    ("shared/CaveLight.luau", f"{SHARED}.CaveLight"),
    ("server/VillageCavern.luau", f"{SERVER}.VillageCavern"),
    ("server/HoleGrid.luau", f"{SERVER}.HoleGrid"),
    ("server/PhysicalMining.luau", f"{SERVER}.PhysicalMining"),
    ("server/ZoneLight.luau", f"{SERVER}.ZoneLight"),
    ("client/UndergroundLight.luau", f"{CLIENT}.UndergroundLight"),
]

CREATE = '''
local shared = game:GetService("ReplicatedStorage"):WaitForChild("Shared")
local made = {}
if not shared:FindFirstChild("CaveLight") then
	local m = Instance.new("ModuleScript")
	m.Name = "CaveLight"
	m.Source = "return {}"
	m.Parent = shared
	table.insert(made, "CaveLight")
end
return "created: " .. table.concat(made, ",")
'''


def main() -> int:
    print(beta_push.text(CREATE, "Edit"))
    bad = 0
    for rel, place in FILES:
        source = (SRC / rel).read_text(encoding="utf-8")
        try:
            answer = beta_push.push(place, source, "Edit")
        except Exception as exc:  # noqa: BLE001
            answer = "ERROR " + str(exc)
        print(f"{place}: {answer}")
        if not answer.startswith("OK"):
            bad += 1
    print(f"pushed {len(FILES) - bad} of {len(FILES)}")
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
