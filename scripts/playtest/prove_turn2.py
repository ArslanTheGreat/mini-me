"""Movement numbers and the turn proof, each read inside one Luau chunk.

Every wait happens inside the chunk that also reads the numbers. A Python sleep between two chunks let the
character die and respawn between the platform build and the read, which read a fallen body (tilt 67).
"""
import base64
import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, "tools")
sys.path.insert(0, "scripts")
sys.path.insert(0, "scripts/playtest")
import deploy  # noqa: E402
from playtest import mcp_http_bridge as B  # noqa: E402

SID = os.environ.get("ROBLOX_MCP_STUDIO_ID", "c75b66e2-e648-4406-a415-904fff6594f9")
OUT = Path("captures/turn-2026-12-14")

SETUP = """
local ch = game:GetService("Players").LocalPlayer.Character
local r = ch:WaitForChild("HumanoidRootPart")
local old = workspace:FindFirstChild("HG_TestRunway")
if old then old:Destroy() end
local plat = Instance.new("Part")
plat.Name = "HG_TestRunway" plat.Size = Vector3.new(1600, 4, 1600) plat.Anchored = true
plat.Position = Vector3.new(0, 300, 0) plat.Parent = workspace
ch:PivotTo(CFrame.new(0, 306, 0))
workspace.CurrentCamera.CFrame = CFrame.lookAt(Vector3.new(0, 312, 40), Vector3.new(0, 310, 0))
task.wait(2)
return string.format("ready at %.1f %.1f %.1f", r.Position.X, r.Position.Y, r.Position.Z)
"""

NUMBERS = """
local ch = game:GetService("Players").LocalPlayer.Character
local hum = ch:FindFirstChildOfClass("Humanoid")
local r = ch.HumanoidRootPart
local function tilt() return math.deg(math.acos(math.clamp(ch.LowerTorso.CFrame.UpVector:Dot(Vector3.yAxis), -1, 1))) end
local function knee(n) return math.deg(math.abs(select(1, n.Transform:ToEulerAnglesXYZ()))) end
local function sample()
	local rows = {}
	for i = 1, 30 do
		local v = (r.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude
		table.insert(rows, string.format("%.2f|%.3f|%.3f|%.1f|%.1f", v, ch.LeftFoot.Position.Y, ch.RightFoot.Position.Y,
			math.max(knee(ch.LeftLowerLeg:FindFirstChild("LeftKnee")), knee(ch.RightLowerLeg:FindFirstChild("RightKnee"))), tilt()))
		task.wait(0.04)
	end
	return table.concat(rows, ";")
end
local out = {}
table.insert(out, "idle:" .. sample())
for _, speed in ipairs({18, 26}) do
	local alive = true
	task.spawn(function()
		for i = 1, 400 do
			if not alive or not hum.Parent then return end
			hum.WalkSpeed = speed
			hum:MoveTo(r.Position + Vector3.new(0, 0, -80))
			task.wait()
		end
	end)
	task.wait(2)
	table.insert(out, speed .. ":" .. sample())
	hum:MoveTo(r.Position)
	alive = false
	task.wait(1)
end
return table.concat(out, " || ")
"""

TURN = """
local ch = game:GetService("Players").LocalPlayer.Character
local hum = ch:FindFirstChildOfClass("Humanoid")
local r = ch.HumanoidRootPart
local dir = Vector3.new(DIR_X, 0, DIR_Z)
local alive = true
task.spawn(function()
	for i = 1, 300 do
		if not alive or not hum.Parent then return end
		hum.WalkSpeed = 18
		hum:MoveTo(r.Position + dir * 80)
		task.wait()
	end
end)
local marks = {}
local at = 0
for _, wait in ipairs({0.12, 0.13, 0.25}) do
	task.wait(wait)
	at = at + wait
	local v = r.AssemblyLinearVelocity
	local flat = Vector3.new(v.X, 0, v.Z)
	local travel = math.deg(math.atan2(-flat.X, -flat.Z))
	local look = r.CFrame.LookVector
	local facing = math.deg(math.atan2(-look.X, -look.Z))
	table.insert(marks, string.format("%.2f|%.1f|%.1f|%.1f|%.1f", at,
		math.abs((facing - travel + 180) % 360 - 180), facing, travel, flat.Magnitude))
end
return table.concat(marks, ";")
"""

RELEASE = """
local ch = game:GetService("Players").LocalPlayer.Character
local hum = ch:FindFirstChildOfClass("Humanoid")
local r = ch.HumanoidRootPart
local before = r.CFrame.LookVector
hum:MoveTo(r.Position)
task.wait(1.2)
local after = r.CFrame.LookVector
return string.format("%.1f|%.1f|%.1f", math.deg(math.acos(math.clamp(before:Dot(after), -1, 1))),
	(r.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude, math.deg(math.acos(math.clamp(ch.LowerTorso.CFrame.UpVector:Dot(Vector3.yAxis), -1, 1))))
"""


def parse(text):
    states = {}
    for block in text.strip().split(" || "):
        name, _, body = block.partition(":")
        rows = []
        for item in body.strip().split(";"):
            p = item.split("|")
            if len(p) != 5:
                continue
            v, lf, rf, knee, tilt = (float(x) for x in p)
            rows.append({"v": v, "lf": lf, "rf": rf, "knee": knee, "tilt": tilt})
        if not rows:
            continue
        lo_l = min(r["lf"] for r in rows)
        lo_r = min(r["rf"] for r in rows)
        planted = sum(1 for r in rows if (r["lf"] - lo_l) < 0.05 or (r["rf"] - lo_r) < 0.05)
        states[name] = {
            "speed": round(sum(r["v"] for r in rows) / len(rows), 1),
            "tilt": round(sum(r["tilt"] for r in rows) / len(rows), 1),
            "knee": round(max(r["knee"] for r in rows)),
            "liftL": round(max(r["lf"] for r in rows) - lo_l, 2),
            "liftR": round(max(r["rf"] for r in rows) - lo_r, 2),
            "planted": round(planted / len(rows), 2),
        }
    return states


def still(name):
    p = deploy.luau("""
local ch = game:GetService("Players").LocalPlayer.Character
local hrp = ch.HumanoidRootPart
local look = Vector3.new(hrp.Position.X, hrp.Position.Y + 0.5, hrp.Position.Z)
local eye = look + hrp.CFrame.RightVector * 7 + hrp.CFrame.LookVector * -7 + Vector3.new(0, 1.0, 0)
return string.format("%.2f %.2f %.2f %.2f %.2f %.2f", eye.X, eye.Y, eye.Z, look.X, look.Y, look.Z)
""", "Client").strip().split()
    ex, ey, ez, lx, ly, lz = (float(v) for v in p)
    res = B.rpc(deploy.bridge_url(), os.environ["ROBLOX_MCP_BRIDGE_TOKEN"], "tools/call",
                {"name": "screen_capture", "arguments": {
                    "capture_id": "D" + name, "studio_id": SID,
                    "camera_position": [ex, ey, ez], "look_at_position": [lx, ly, lz]}}, 150)
    OUT.mkdir(parents=True, exist_ok=True)
    for c in res.get("content", []):
        blob = c.get("data") if c.get("type") == "image" else (c.get("resource") or {}).get("blob")
        if blob:
            (OUT / (name + ".png")).write_bytes(base64.b64decode(blob))
            return str(OUT / (name + ".png"))
    return "no image " + json.dumps(res)[:80]


def start_play():
    deploy.ensure_edit()
    if deploy.mode() == "Play":
        deploy.call("start_stop_play", 120, is_start=False)
        time.sleep(2)
    deploy.call("start_stop_play", 120, is_start=True)
    time.sleep(16)


def main():
    start_play()
    print("setup:", deploy.luau(SETUP, "Client").strip()[:40])
    print("numbers:", json.dumps(parse(deploy.luau(NUMBERS, "Client", timeout=180))))
    for label, dx, dz in (("strafe-right", 1, 0), ("backpedal", 0, 1)):
        print(label, deploy.luau(TURN.replace("DIR_X", str(dx)).replace("DIR_Z", str(dz)), "Client").strip()[:140])
        print("  still:", still(label + "-198"))
        print("  released:", deploy.luau(RELEASE, "Client").strip()[:60])
        time.sleep(0.8)
    deploy.luau('local p = workspace:FindFirstChild("HG_TestRunway") if p then p:Destroy() end return "ok"', "Client")
    deploy.call("start_stop_play", 120, is_start=False)
    time.sleep(2)
    print("mode:", deploy.mode())


if __name__ == "__main__":
    main()
