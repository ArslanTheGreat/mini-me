#!/usr/bin/env python3
"""Pass 155: measure the grip and the swing in one Play session, and take the picture.

    python3 tools/p155_grip.py measure          # play, equip, markers, picture, both poses
    python3 tools/p155_grip.py shot <path>      # just the documented screen_capture call
    python3 tools/p155_grip.py clean            # remove the two markers

The picture call is the one `scripts/playtest/mcp_http_bridge.py look` makes:
`screen_capture` with `capture_id` and `studio_id` only. No camera arguments: those came back
as an empty answer on pass 154.
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

from playtest.mcp_http_bridge import call as raw_call, result_text, save_images, image_bytes  # noqa: E402

SID = os.environ.get("ROBLOX_MCP_STUDIO_ID") or "ad08a4a4-b86f-4ad8-9203-de108bdc0a36"
URL = os.environ["ROBLOX_MCP_BRIDGE_URL"]
TOKEN = os.environ["ROBLOX_MCP_BRIDGE_TOKEN"]


def text(tool: str, timeout: float = 90.0, **arguments) -> str:
    arguments.setdefault("studio_id", SID)
    return result_text(raw_call(URL, TOKEN, timeout, tool, **arguments))


def luau(code: str, datamodel: str = "Client", timeout: float = 120.0) -> str:
    return text("execute_luau", timeout, code=code, datamodel_type=datamodel)


def shot(out: Path, capture_id: str = "P155_Grip") -> dict:
    result = raw_call(URL, TOKEN, 180, "screen_capture", capture_id=capture_id, studio_id=SID)
    raw = image_bytes(result)
    saved = save_images(result, out.parent, out.stem) if raw else []
    return {"bytes": [len(payload) for payload, _mime in raw],
            "files": [str(path) for path in saved],
            "keys": sorted(result.keys()) if isinstance(result, dict) else str(type(result))}


EQUIP = """
local p = game:GetService("Players"):GetPlayers()[1]
if not p or not p.Character then return "no character" end
local ToolOwn = require(game:GetService("ServerScriptService"):WaitForChild("BetaServer"):WaitForChild("ToolOwn"))
local ok, line = pcall(function() return ToolOwn.equip(p, "pickaxe") end)
if not ok then return "equip error: " .. tostring(line) end
task.wait(0.5)
local handle = p.Character:FindFirstChild("Starter Pickaxe") and p.Character["Starter Pickaxe"]:FindFirstChild("Handle")
return string.format("%s | handle %s | %s", line, tostring(handle and handle.Size), tostring(handle and handle.CFrame))
"""

MARKERS = """
local p = game:GetService("Players").LocalPlayer
local char = p.Character
local tool = char:FindFirstChild("Starter Pickaxe")
local handle = tool and tool:FindFirstChild("Handle")
if not handle then return "no handle" end
for _, name in ipairs({"P155_Red_PlusX", "P155_Blue_MinusX"}) do
	local old = workspace:FindFirstChild(name)
	if old then old:Destroy() end
end
local function marker(name, colour, x)
	local m = Instance.new("Part")
	m.Name = name
	m.Size = Vector3.new(0.16, 0.16, 0.16)
	m.Color = colour
	m.Material = Enum.Material.Neon
	m.Anchored = false
	m.CanCollide = false
	m.CanQuery = false
	m.CanTouch = false
	m.Massless = true
	m.CFrame = handle.CFrame * CFrame.new(x, 0, 0)
	m.Parent = workspace
	local weld = Instance.new("WeldConstraint")
	weld.Part0 = handle
	weld.Part1 = m
	weld.Parent = m
	return m
end
local plus = marker("P155_Red_PlusX", Color3.fromRGB(255, 0, 0), handle.Size.X / 2)
local minus = marker("P155_Blue_MinusX", Color3.fromRGB(0, 40, 255), -handle.Size.X / 2)
task.wait(0.2)
local centre = handle.CFrame.Position
return string.format("handle %.3f x %.3f x %.3f at %.2f,%.2f,%.2f | +X end (red) %.2f,%.2f,%.2f | -X end (blue) %.2f,%.2f,%.2f | +X %.2f studs from centre",
	handle.Size.X, handle.Size.Y, handle.Size.Z, centre.X, centre.Y, centre.Z,
	plus.Position.X, plus.Position.Y, plus.Position.Z,
	minus.Position.X, minus.Position.Y, minus.Position.Z,
	(plus.Position - centre).Magnitude)
"""

CLEAN = """
local gone = 0
for _, name in ipairs({"P155_Red_PlusX", "P155_Blue_MinusX"}) do
	local old = workspace:FindFirstChild(name)
	if old then old:Destroy() gone += 1 end
end
return "markers removed: " .. tostring(gone)
"""

# Write one key's pose from PickaxeClip into the rig, then read the tool's two ends against the facing.
POSE = """
local frame = FRAME
local p = game:GetService("Players").LocalPlayer
local char = p.Character
local hum = char:FindFirstChildOfClass("Humanoid")
local root = char:FindFirstChild("HumanoidRootPart")
local tool = char:FindFirstChild("Starter Pickaxe")
local handle = tool and tool:FindFirstChild("Handle")
if not handle then return "no handle" end
local Clip = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeClip"))
local animator = hum:FindFirstChildOfClass("Animator")
for _, t in ipairs(animator:GetPlayingAnimationTracks()) do t:Stop(0) end
local RunService = game:GetService("RunService")
local function jointOf(name)
	local part = char:FindFirstChild(name == "RightShoulder" and "RightUpperArm" or (name == "RightElbow" and "RightLowerArm" or "UpperTorso"))
	return part and part:FindFirstChild(name)
end
local pose = Clip.poseAt(frame)
local bases = {}
for name, target in pairs(pose) do
	local j = jointOf(name)
	if j then bases[name] = j.Transform end
end
local stop
stop = RunService.PreSimulation:Connect(function()
	for name, target in pairs(pose) do
		local j = jointOf(name)
		if j then j.Transform = bases[name] * target end
	end
end)
task.wait(0.2)
local facing = root.CFrame.LookVector
local plus = handle.CFrame * Vector3.new(handle.Size.X / 2, 0, 0)
local minus = handle.CFrame * Vector3.new(-handle.Size.X / 2, 0, 0)
local hand = char.RightHand.Position
local function ahead(v) return (v - root.Position):Dot(facing) end
local line = string.format("frame %d: facing %.2f,%.2f,%.2f | +X end at %.2f,%.2f,%.2f (%.2f ahead, %.2f over root) | -X end at %.2f,%.2f,%.2f (%.2f ahead, %.2f over root) | fist %.2f ahead, %.2f over root",
	frame, facing.X, facing.Y, facing.Z, plus.X, plus.Y, plus.Z, ahead(plus), plus.Y - root.Position.Y,
	minus.X, minus.Y, minus.Z, ahead(minus), minus.Y - root.Position.Y,
	ahead(hand), hand.Y - root.Position.Y)
stop:Disconnect()
for name in pairs(bases) do
	local j = jointOf(name)
	if j then j.Transform = bases[name] end
end
return line
"""


def wait_play(limit: float = 30.0) -> str:
    deadline = time.time() + limit
    last = ""
    while time.time() < deadline:
        try:
            last = text("get_studio_state", 30)
            if '"Edit"' in last and '"Play"' not in last:
                time.sleep(1.0)
                continue
            if "Play" in last:
                return last[:200]
        except Exception as exc:  # noqa: BLE001
            last = str(exc)
        time.sleep(1.0)
    return "not in play: " + last[:200]


def main() -> int:
    action = sys.argv[1] if len(sys.argv) > 1 else "measure"
    if action == "shot":
        out = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "captures" / "p155" / "grip-markers.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        print(json.dumps(shot(out), indent=1))
        return 0
    if action == "clean":
        print(luau(CLEAN))
        return 0
    if action == "pose":
        print(luau(POSE.replace("FRAME", str(int(sys.argv[2])))))
        return 0
    if action == "measure":
        out = ROOT / "captures" / "p155" / "grip-markers.png"
        out.parent.mkdir(parents=True, exist_ok=True)
        print("play:", text("start_stop_play", 180, is_start=True))
        print("state:", wait_play())
        time.sleep(2.0)
        print("equip:", luau(EQUIP, "Server"))
        print("markers:", luau(MARKERS))
        print("shot:", json.dumps(shot(out)))
        print("pose4:", luau(POSE.replace("FRAME", "2")))
        print("pose7:", luau(POSE.replace("FRAME", "3")))
        return 0
    print("unknown action", action)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
