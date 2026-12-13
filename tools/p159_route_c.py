#!/usr/bin/env python3
"""Pass 159: route C in the real place - hold the clip at a frame, photograph it, read the numbers.

    python3 tools/p159_route_c.py play            # start Play, equip the pickaxe
    python3 tools/p159_route_c.py probe           # where the character stands, what is near it
    python3 tools/p159_route_c.py stand <name>    # stand 5 studs in front of a part, facing it
    python3 tools/p159_route_c.py picture <frame> <path>   # hold frame, swing, photograph, read numbers
    python3 tools/p159_route_c.py cost            # time attach/clear and one apply() call
    python3 tools/p159_route_c.py cleanup         # kill, respawn, interrupt: no motors left
    python3 tools/p159_route_c.py shot <path>     # plain screen_capture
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
URL = os.environ.get("ROBLOX_MCP_BRIDGE_URL", "")
TOKEN = os.environ.get("ROBLOX_MCP_BRIDGE_TOKEN", "")


def text(tool: str, timeout: float = 90.0, **arguments) -> str:
    arguments.setdefault("studio_id", SID)
    return result_text(raw_call(URL, TOKEN, timeout, tool, **arguments))


def luau(code: str, datamodel: str = "Client", timeout: float = 120.0) -> str:
    return text("execute_luau", timeout, code=code, datamodel_type=datamodel)


def shot(out: Path, capture_id: str = "P159_RouteC") -> dict:
    result = raw_call(URL, TOKEN, 180, "screen_capture", capture_id=capture_id, studio_id=SID)
    raw = image_bytes(result)
    saved = save_images(result, out.parent, out.stem) if raw else []
    return {
        "bytes": [len(payload) for payload, _mime in raw],
        "files": [str(path) for path in saved],
    }


READY = """
local p = game:GetService("Players").LocalPlayer
local char = p.Character
local tool = char and char:FindFirstChild("Starter Pickaxe")
local handle = tool and tool:FindFirstChild("Handle")
return string.format("rig=%s tool=%s hum=%s", tostring(char ~= nil and char:FindFirstChild("RightUpperArm") ~= nil), tostring(handle ~= nil), tostring(char ~= nil and char:FindFirstChildOfClass("Humanoid") ~= nil))
"""


def ready(limit: float = 90.0) -> str:
    """Wait until the playing character has its R15 rig and the pickaxe in hand."""
    deadline = time.time() + limit
    last = ""
    while time.time() < deadline:
        try:
            last = luau(READY, "Client", 30)
        except Exception as exc:  # noqa: BLE001
            last = str(exc)
        if "rig=true" in last and "tool=true" in last:
            return last
        if "tool=false" in last:
            try:
                luau(SETUP, "Server", 60)
            except Exception:  # noqa: BLE001
                pass
        if "Edit mode" in last:
            try:
                text("start_stop_play", 180, is_start=True)
            except Exception:  # noqa: BLE001
                pass
        time.sleep(1.5)
    return "not ready: " + last[:180]


def wait_play(limit: float = 40.0) -> str:
    deadline = time.time() + limit
    last = ""
    while time.time() < deadline:
        try:
            last = text("get_studio_state", 30)
            if '"Play"' in last or "'Play'" in last:
                return last[:160]
        except Exception as exc:  # noqa: BLE001
            last = str(exc)
        time.sleep(1.0)
    return "not in play: " + last[:160]


SETUP = """
local P = game:GetService("Players")
local p = P:GetPlayers()[1]
if not p or not p.Character then return "no character" end
local ToolOwn = require(game:GetService("ServerScriptService"):WaitForChild("BetaServer"):WaitForChild("ToolOwn"))
local ok, line = pcall(function() return ToolOwn.equip(p, "pickaxe") end)
task.wait(0.6)
local char = p.Character
local handle = char:FindFirstChild("Starter Pickaxe") and char["Starter Pickaxe"]:FindFirstChild("Handle")
return string.format("%s | handle %s | root %s", tostring(line), tostring(handle ~= nil), tostring(p.Character:FindFirstChild("HumanoidRootPart")) )
"""

PROBE = """
local p = game:GetService("Players"):GetPlayers()[1]
local root = p and p.Character and p.Character:FindFirstChild("HumanoidRootPart")
if not root then return "no root" end
local here = root.Position
local rows = {}
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("BasePart") and d ~= root.Parent then
		local dist = (d.Position - here).Magnitude
		if dist < 70 then
			table.insert(rows, { d.Name, math.floor(dist), d.Size.X, d.Size.Y, d.Size.Z })
		end
	end
end
table.sort(rows, function(a, b) return a[2] < b[2] end)
local out = { string.format("root %.2f,%.2f,%.2f", here.X, here.Y, here.Z) }
for i = 1, math.min(18, #rows) do
	local r = rows[i]
	table.insert(out, string.format("%s d=%d size=%.1fx%.1fx%.1f", r[1], r[2], r[3], r[4], r[5]))
end
return table.concat(out, " | ")
"""

STAND = """
local name = NAME
local p = game:GetService("Players"):GetPlayers()[1]
local char = p and p.Character
local root = char and char:FindFirstChild("HumanoidRootPart")
if not root then return "no root" end
local target
for _, d in ipairs(workspace:GetDescendants()) do
	if d:IsA("BasePart") and d.Name == name then target = d break end
end
if not target then return "no part named " .. name end
local spot = target.Position + target.CFrame.LookVector * 0
-- stand on the side the character can see: 6 studs out from the part, one stud above its centre
local away = (target.Position - (root.Position + Vector3.new(0, 0, 0))).Unit
local standAt = target.Position + away * 6
local hum = char:FindFirstChildOfClass("Humanoid")
root.CFrame = CFrame.lookAt(Vector3.new(standAt.X, target.Position.Y + 2.0, standAt.Z), target.Position)
task.wait(0.3)
return string.format("stood at %.2f,%.2f,%.2f facing %s at %.2f,%.2f,%.2f", root.Position.X, root.Position.Y, root.Position.Z, target.Name, target.Position.X, target.Position.Y, target.Position.Z)
"""

CAMERA = """
local p = game:GetService("Players").LocalPlayer
local cam = workspace.CurrentCamera
cam.CameraType = Enum.CameraType.Scriptable
cam.FieldOfView = 34
if _G.P159Cam then _G.P159Cam:Disconnect() end
_G.P159Cam = game:GetService("RunService").RenderStepped:Connect(function()
	local char = p.Character
	local root = char and char:FindFirstChild("HumanoidRootPart")
	if not root then return end
	cam.CFrame = CFrame.lookAt(root.Position + root.CFrame.RightVector * 8.5 + Vector3.new(0, 2.2, 0), root.Position + Vector3.new(0, 1.4, 0))
end)
return "camera: scriptable, 8.5 studs on the right, 34 degrees"
"""

HOLD = """
local p = game:GetService("Players"):GetPlayers()[1]
if not p then return "no player" end
local value = T
if value == "off" then
	p:SetAttribute("HG_SwingHold", nil)
	return "hold off"
end
p:SetAttribute("HG_SwingHold", tonumber(value))
return "hold at " .. tostring(value) .. " s"
"""

SWING = """
local p = game:GetService("Players"):GetPlayers()[1]
local char = p and p.Character
if not char then return "no character" end
local Swing = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeSwing"))
local length = Swing.play(char, "swing", nil)
task.wait(0.55)
local motors = {}
for _, row in ipairs({{"RightUpperArm", "RightShoulder"}, {"RightLowerArm", "RightElbow"}, {"UpperTorso", "Waist"}}) do
	local part = char:FindFirstChild(row[1])
	local motor = part and part:FindFirstChild("HG" .. row[2] .. "Motor")
	if motor then table.insert(motors, motor.Name) end
end
return string.format("play %.3f s | source %s | motors %s | chain %s",
	length, tostring(char:GetAttribute("HG_SwingSource")), table.concat(motors, ","), tostring(char:GetAttribute("HG_MotorChain")))
"""

# The six numbers, read on the server where the rig actually moves.
NUMBERS = """
local F = FRAME
local p = game:GetService("Players"):GetPlayers()[1]
local char = p and p.Character
if not char then return "no character" end
local root = char:FindFirstChild("HumanoidRootPart")
local tool = char:FindFirstChild("Starter Pickaxe")
local handle = tool and tool:FindFirstChild("Handle")
local hand = char:FindFirstChild("RightHand")
if not root or not handle or not hand then return "no root/handle/hand" end
local facing = root.CFrame.LookVector
local head = handle.CFrame * Vector3.new(handle.Size.X * 0.5, 0, 0)
local function ahead(v) return (v - root.Position):Dot(facing) end
return string.format("frame %d | blade %+.2f ahead %+.2f up | fist %+.2f ahead %+.2f up | motors %s",
	F, ahead(head), head.Y - root.Position.Y, ahead(hand.Position), hand.Position.Y - root.Position.Y,
	tostring(char:GetAttribute("HG_MotorChain")))
"""

RELEASE = """
local p = game:GetService("Players"):GetPlayers()[1]
local char = p and p.Character
if not char then return "no character" end
p:SetAttribute("HG_SwingHold", nil)
local Swing = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeSwing"))
Swing.release(char)
task.wait(0.35)
local left = {}
for _, row in ipairs({{"RightUpperArm", "RightShoulder"}, {"RightLowerArm", "RightElbow"}, {"UpperTorso", "Waist"}}) do
	local part = char:FindFirstChild(row[1])
	if part and part:FindFirstChild("HG" .. row[2] .. "Motor") then table.insert(left, row[2]) end
end
local flags = {}
for _, pairRow in ipairs({{"RightUpperArm", "RightShoulder"}, {"RightLowerArm", "RightElbow"}, {"UpperTorso", "Waist"}}) do
	local part = char:FindFirstChild(pairRow[1])
	local c = part and part:FindFirstChild(pairRow[2])
	if c then table.insert(flags, pairRow[2] .. "=" .. tostring(c.Enabled)) end
end
return string.format("release: motors left %d (%s) | constraints %s",
	#left, table.concat(left, ","), table.concat(flags, ","))
"""

COST = """
local p = game:GetService("Players"):GetPlayers()[1]
local char = p and p.Character
if not char then return "no character" end
local Chain = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeMotorChain"))
local Clip = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeClip"))
local pose = Clip.sample(6 / 30)
local chain = Chain.attach(char)
if not chain then return "no chain" end
local runs = 3000
local t0 = os.clock()
for i = 1, runs do
	Chain.apply(chain, pose)
end
local perApply = (os.clock() - t0) / runs
Chain.clear(char)
local setups = 60
local t1 = os.clock()
for i = 1, setups do
	local c = Chain.attach(char)
	Chain.clear(char)
end
local perSwing = (os.clock() - t1) / setups
local frameBudget = 1 / 60
return string.format("apply %.1f us per frame (%.4f%% of a 60 fps frame) | attach+clear %.1f us per swing | %d motor writes per frame | frame %.3f ms",
	perApply * 1e6, perApply / frameBudget * 100, perSwing * 1e6, 3, frameBudget * 1000)
"""

CLEANUP = """
local p = game:GetService("Players"):GetPlayers()[1]
local char = p and p.Character
if not char then return "no character" end
local Chain = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeMotorChain"))
local Swing = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("PickaxeSwing"))
local function motorsOn(c)
	local names = {}
	for _, row in ipairs({{"RightUpperArm", "RightShoulder"}, {"RightLowerArm", "RightElbow"}, {"UpperTorso", "Waist"}}) do
		local part = c:FindFirstChild(row[1])
		if part and part:FindFirstChild("HG" .. row[2] .. "Motor") then table.insert(names, row[2]) end
	end
	return #names
end
local out = {}
-- 1: a second tap while the first swing is still running
p:SetAttribute("HG_SwingHold", 4 / 30)
Swing.play(char, "swing", nil)
task.wait(0.25)
local second = Swing.play(char, "swing", nil)
task.wait(0.25)
table.insert(out, string.format("second tap: motors %d", motorsOn(char)))
-- 2: release mid-swing
p:SetAttribute("HG_SwingHold", nil)
Swing.release(char)
task.wait(0.4)
table.insert(out, string.format("release mid-swing: motors %d", motorsOn(char)))
-- 3: death
Swing.play(char, "swing", nil)
task.wait(0.2)
local hum = char:FindFirstChildOfClass("Humanoid")
hum.Health = 0
task.wait(0.8)
table.insert(out, string.format("death: motors %d", motorsOn(char)))
-- 4: respawn
local ok, newChar = pcall(function()
	local got = p.CharacterAdded:Wait()
	return got
end)
task.wait(1.0)
local now = p.Character
table.insert(out, string.format("respawn: motors %d on the new character", motorsOn(now or char)))
-- 5: a raw orphan, then attach must clear it
local part = now and now:FindFirstChild("RightUpperArm")
if part then
	local stray = Instance.new("Motor6D")
	stray.Name = "HGRightShoulderMotor"
	stray.Parent = part
	local made = Chain.attach(now)
	table.insert(out, string.format("stray motor then attach: chain %s, motors %d", tostring(made ~= nil), motorsOn(now)))
	Chain.clear(now)
	table.insert(out, string.format("after clear: motors %d", motorsOn(now)))
end
return table.concat(out, " | ")
"""


def main() -> int:
    action = sys.argv[1] if len(sys.argv) > 1 else "play"
    out_dir = ROOT / "captures" / "p159"
    out_dir.mkdir(parents=True, exist_ok=True)
    if action == "shot":
        print(json.dumps(shot(Path(sys.argv[2]) if len(sys.argv) > 2 else out_dir / "shot.png")))
    elif action == "session":
        print("ready:", ready())
        print("stand:", luau(STAND.replace("NAME", '"Rift"'), "Server"))
        print("camera:", luau(CAMERA, "Client"))
    elif action == "ready":
        print(ready())
    elif action == "play":
        print("play:", text("start_stop_play", 180, is_start=True))
        print("state:", wait_play())
        time.sleep(2.0)
        print("setup:", luau(SETUP, "Server"))
        print("camera:", luau(CAMERA, "Client"))
    elif action == "probe":
        print(luau(PROBE, "Server"))
    elif action == "stand":
        print(luau(STAND.replace("NAME", json.dumps(sys.argv[2])), "Server"))
    elif action == "hold":
        print(luau(HOLD.replace("T", sys.argv[2])))
    elif action == "swing":
        print(luau(SWING))
    elif action == "numbers":
        print(luau(NUMBERS.replace("FRAME", sys.argv[2])))
    elif action == "release":
        print(luau(RELEASE))
    elif action == "cost":
        print(luau(COST))
    elif action == "cleanup":
        print(luau(CLEANUP))
    elif action == "picture":
        frame = sys.argv[2]
        path = Path(sys.argv[3]) if len(sys.argv) > 3 else out_dir / f"frame{frame}.png"
        path.parent.mkdir(parents=True, exist_ok=True)
        print("hold:", luau(HOLD.replace("T", str(int(frame) / 30)), timeout=60))
        print("swing:", luau(SWING))
        time.sleep(0.3)
        print("shot:", json.dumps(shot(path)))
        print("numbers:", luau(NUMBERS.replace("FRAME", frame)))
        print("release:", luau(RELEASE))
    else:
        print("unknown action", action)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
