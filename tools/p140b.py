#!/usr/bin/env python3
"""pass 140b: push the creature behaviour module, the idle fix and the boot hook."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import beta_push  # noqa: E402

SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SERVER = "ServerScriptService.BetaServer"
CLIENT = "StarterPlayer.StarterPlayerScripts.BetaClient"

CREATE = '''
local server = game:GetService("ServerScriptService"):WaitForChild("BetaServer")
local made = {}
if not server:FindFirstChild("CreatureLife") then
	local m = Instance.new("ModuleScript")
	m.Name = "CreatureLife"
	m.Source = "return {}"
	m.Parent = server
	table.insert(made, "CreatureLife")
end
return "created: " .. table.concat(made, ",")
'''

FILES = [
    ("server/CreatureLife.luau", f"{SERVER}.CreatureLife"),
    ("server/VillageCavern.luau", f"{SERVER}.VillageCavern"),
    ("client/CreatureIdle.luau", f"{CLIENT}.CreatureIdle"),
]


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
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
