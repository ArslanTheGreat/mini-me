#!/usr/bin/env python3
"""pass 139: the one real Play check. Stand in each area, read this client's light, and land one hit."""
from __future__ import annotations

import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import beta_bridge  # noqa: E402

READ = r'''
local L = game:GetService("Lighting")
return string.format("bright=%.2f amb=%d/%d/%d out=%d/%d/%d fog=%d/%d/%d %.0f..%.0f clock=%.2f area=%s dark=%s",
	L.Brightness,
	math.floor(L.Ambient.R*255), math.floor(L.Ambient.G*255), math.floor(L.Ambient.B*255),
	math.floor(L.OutdoorAmbient.R*255), math.floor(L.OutdoorAmbient.G*255), math.floor(L.OutdoorAmbient.B*255),
	math.floor(L.FogColor.R*255), math.floor(L.FogColor.G*255), math.floor(L.FogColor.B*255),
	L.FogStart, L.FogEnd, L.ClockTime,
	tostring(workspace:GetAttribute("HG_CaveArea")), tostring(workspace:GetAttribute("HG_DarkZone")))
'''

STAND = '''
local pl = game:GetService("Players"):GetPlayers()[1]
local ch = pl and pl.Character
local root = ch and ch:FindFirstChild("HumanoidRootPart")
if not root then return "no character" end
local fc = game:GetService("ServerStorage"):FindFirstChild("FallControl")
if fc then fc:Invoke("Forget", pl) end
root.CFrame = CFrame.new(__AT__)
root.AssemblyLinearVelocity = Vector3.zero
return "stood"
'''

PLACES = {
    "mine": "4356, -73, 1019",
    "vault": "4352, -115, 1110",
    "deep hall": "4040, -60, 600",
    "deep hall low": "4020, -50, 598",
    "surface": "4003, 6, 816",
}


def main() -> int:
    for name, at in PLACES.items():
        print(name, beta_bridge.text("execute_luau", 60, code=STAND.replace("__AT__", at), datamodel_type="Server"))
        time.sleep(1.4)
        print("   ", beta_bridge.text("execute_luau", 60, code=READ, datamodel_type="Client"))
    print("hit:", beta_bridge.text("execute_luau", 90,
                                   code=(ROOT / "tools" / "probe" / "p139hit.luau").read_text(),
                                   datamodel_type="Server"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
