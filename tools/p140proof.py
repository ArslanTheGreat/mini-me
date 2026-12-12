#!/usr/bin/env python3
"""pass 140 proof: ten swings in a row, the arm numbers, and two stills.

The stand, the equip, the ten swings and both stills all run on the game's own client, through
`Tool:Activate()` - the same path a click takes.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

import beta_bridge  # noqa: E402
import p139shot  # noqa: E402

PROBE = ROOT / "tools" / "probe"
OUT = ROOT / "projects" / "hidden-gems-beta" / "captures" / "p140"

TEN = """
local pl = game.Players.LocalPlayer
local ch = pl.Character
local arm = ch:FindFirstChild("RightUpperArm")
local function ang(a, b)
	local d = a.LookVector:Dot(b.LookVector)
	return math.deg(math.acos(math.clamp(d, -1, 1)))
end
task.wait(3.0)
local rest = arm.CFrame
for _, n in ipairs({"HG_ArmWindup", "HG_ArmContact", "HG_ArmPeak", "HG_ArmRest", "HG_ArmDrift", "HG_ArmSwings", "HG_ToolLag"}) do
	ch:SetAttribute(n, nil)
end
local tool
for _, t in ipairs(ch:GetChildren()) do
	if t:IsA("Tool") then tool = t break end
end
if not tool then return "no tool in hand" end
for _ = 1, 10 do
	tool:Activate()
	task.wait(1.05)
end
task.wait(1.2)
local after = arm.CFrame
local out = { string.format("tool=%s", tool.Name) }
table.insert(out, string.format("armDriftPart=%.3f", ang(rest, after)))
for _, n in ipairs({"HG_ArmWindup", "HG_ArmContact", "HG_ArmPeak", "HG_ArmRest", "HG_ArmDrift", "HG_ArmSwings", "HG_ToolLag"}) do
	table.insert(out, string.format("%s=%s", n, tostring(ch:GetAttribute(n))))
end
return table.concat(out, "\\n")
"""

SLOW = """
local pl = game.Players.LocalPlayer
local ch = pl.Character
local tool
for _, t in ipairs(ch:GetChildren()) do
	if t:IsA("Tool") then tool = t break end
end
if not tool then return "no tool" end
pl:SetAttribute("HG_SwingSlow", 0.15)
task.wait(0.2)
tool:Activate()
return "slow swing started"
"""

RESET = """
local pl = game.Players.LocalPlayer
local ch = pl.Character
pl:SetAttribute("HG_SwingSlow", nil)
local arm = ch:FindFirstChild("RightUpperArm")
local tool
for _, t in ipairs(ch:GetChildren()) do
	if t:IsA("Tool") then tool = t break end
end
return string.format("at rest, arm=%s swings=%s rest=%s pitch=%s", tostring(arm.CFrame.LookVector),
	tostring(ch:GetAttribute("HG_ArmSwings")), tostring(ch:GetAttribute("HG_ArmRest")), tostring(ch:GetAttribute("HG_ArmPitch")))
"""


def client(code: str) -> str:
    return beta_bridge.text("execute_luau", 120, code=code, datamodel_type="Client")


def main() -> int:
    print(p139shot.stand((4360, -73, 1018)))
    print(beta_bridge.text("execute_luau", 60, code=(PROBE / "p140equip.luau").read_text(), datamodel_type="Server"))
    time.sleep(0.6)
    print("--- ten swings ---")
    print(client(TEN))
    time.sleep(0.5)
    print("--- still at the contact frame ---")
    print(client(SLOW))
    time.sleep(1.75)
    OUT.mkdir(parents=True, exist_ok=True)
    for name, cam in (("contact-a", (4368.5, -70.0, 1012)), ("contact-b", (4368.5, -70.0, 1024))):
        path = p139shot.shot(name, cam, (4359, -71.6, 1018))
        OUT.joinpath(path.name).write_bytes(path.read_bytes())
        print(name, path.stat().st_size)
    time.sleep(3.4)
    path = p139shot.shot("rest", (4368.5, -70.0, 1012), (4359, -71.6, 1018))
    OUT.joinpath(path.name).write_bytes(path.read_bytes())
    print("rest", path.stat().st_size)
    print(client(RESET))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
