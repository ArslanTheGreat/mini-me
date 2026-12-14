"""Hold each of the eight headings for half a second and read the body against its travel.

For each heading: the angle between facing and travel, the foot lift, the hip swing (so the legs still swing),
the heading name the runner picked, and the speed. Then two stills: a forward-left and a right strafe.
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
OUT = Path("captures/dirs-2026-12-14")

SETUP = """
local ch = game:GetService("Players").LocalPlayer.Character
local r = ch:WaitForChild("HumanoidRootPart")
local old = workspace:FindFirstChild("HG_TestRunway")
if old then old:Destroy() end
local plat = Instance.new("Part")
plat.Name = "HG_TestRunway" plat.Size = Vector3.new(1600, 4, 1600) plat.Anchored = true
plat.Position = Vector3.new(0, 300, 0) plat.Parent = workspace
ch:PivotTo(CFrame.new(0, 306, 0) * CFrame.Angles(0, 0, 0))
workspace.CurrentCamera.CFrame = CFrame.lookAt(Vector3.new(0, 312, 40), Vector3.new(0, 310, 0))
task.wait(2)
return "ready"
"""

EIGHT = """
local ch = game:GetService("Players").LocalPlayer.Character
local hum = ch:FindFirstChildOfClass("Humanoid")
local root = ch.HumanoidRootPart
local hips = { root, ch.LeftUpperLeg:FindFirstChild("LeftHip"), ch.RightUpperLeg:FindFirstChild("RightHip") }
local function hipDeg(joint) return math.deg(select(1, joint.Transform:ToEulerAnglesXYZ())) end
local dirs = {
	{ "forward", 0, -1 }, { "forwardLeft", -1, -1 }, { "left", -1, 0 }, { "backLeft", -1, 1 },
	{ "back", 0, 1 }, { "backRight", 1, 1 }, { "right", 1, 0 }, { "forwardRight", 1, -1 },
}
local out = {}
for _, d in ipairs(dirs) do
	local name, dx, dz = d[1], d[2], d[3]
	local unit = Vector3.new(dx, 0, dz).Unit
	-- start each hold from a still body so the turn begins from the same place every time
	hum:MoveTo(root.Position)
	task.wait(0.4)
	local lfY, rfY, hipMin, hipMax, speed = {}, {}, 999, -999, 0
	local faceAngle, travelAngle = 0, 0
	for i = 1, 25 do
		hum.WalkSpeed = 18
		hum:MoveTo(root.Position + unit * 80)
		task.wait(0.02)
		table.insert(lfY, ch.LeftFoot.Position.Y)
		table.insert(rfY, ch.RightFoot.Position.Y)
		local h = hipDeg(ch.LeftUpperLeg:FindFirstChild("LeftHip"))
		hipMin = math.min(hipMin, h) hipMax = math.max(hipMax, h)
		local v = (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1))
		speed = speed + v.Magnitude
		local look = root.CFrame.LookVector
		faceAngle = math.deg(math.atan2(-look.X, -look.Z))
		travelAngle = math.deg(math.atan2(-v.X, -v.Z))
	end
	local function span(t) return math.max(table.unpack(t)) - math.min(table.unpack(t)) end
	local facing = ((faceAngle - travelAngle + 180) % 360) - 180
	table.insert(out, string.format("%s|%.1f|%.2f|%.1f|%s|%.1f", name, math.abs(facing),
		math.max(span(lfY), span(rfY)), hipMax - hipMin, tostring(ch:GetAttribute("HG_Heading")), speed / 25))
	hum:MoveTo(root.Position)
	task.wait(0.3)
end
return table.concat(out, ";")
"""

# A still needs the body mid-stride, so the hold runs in its own thread and is stopped by a second chunk.
START_HOLD = """
local ch = game:GetService("Players").LocalPlayer.Character
local hum = ch:FindFirstChildOfClass("Humanoid")
local root = ch.HumanoidRootPart
local unit = Vector3.new(DX, 0, DZ).Unit
hum:MoveTo(root.Position) task.wait(0.4)
_G.HGHold = { alive = true }
local hold = _G.HGHold
task.spawn(function()
	while hold.alive do
		if not hum.Parent then return end
		hum.WalkSpeed = 18
		hum:MoveTo(root.Position + unit * 80)
		task.wait()
	end
end)
task.wait(0.55)
local v = root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)
return string.format("%.2f|%.2f|%.2f|%.1f", root.Position.X, root.Position.Z, root.Position.Y, v.Magnitude)
"""

STOP_HOLD = """
if _G.HGHold then _G.HGHold.alive = false end
local ch = game:GetService("Players").LocalPlayer.Character
local r = ch.HumanoidRootPart
ch.Humanoid:MoveTo(r.Position)
return "stopped"
"""


WALK = """
local ch = game:GetService("Players").LocalPlayer.Character
local hum = ch:FindFirstChildOfClass("Humanoid")
local root = ch.HumanoidRootPart
local unit = Vector3.new(0, 0, -1)
local rows = {}
local lastL, lastR, lastT = nil, nil, os.clock()
for i = 1, 80 do
	hum.WalkSpeed = 18
	hum:MoveTo(root.Position + unit * 80)
	task.wait(0.02)
	if i % 2 == 0 then
		local t = os.clock()
		local dt = math.max(t - lastT, 0.005)
		lastT = t
		local lf = ch.LeftFoot.Position
		local rf = ch.RightFoot.Position
		local rp = root.Position
		local relL = Vector3.new(lf.X - rp.X, 0, lf.Z - rp.Z)
		local relR = Vector3.new(rf.X - rp.X, 0, rf.Z - rp.Z)
		local slipL = lastL and (relL - lastL).Magnitude / dt or 0
		local slipR = lastR and (relR - lastR).Magnitude / dt or 0
		lastL, lastR = relL, relR
		local v = (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude
		table.insert(rows, string.format("%.2f|%.3f|%.3f|%.2f|%.2f", v, lf.Y, rf.Y, slipL, slipR))
	end
end
hum:MoveTo(root.Position)
return table.concat(rows, ";")
"""


def walk_summary(text):
    rows = []
    for item in text.strip().split(";"):
        p = item.split("|")
        if len(p) != 5:
            continue
        v, lf, rf, sl, sr = (float(x) for x in p)
        rows.append({"v": v, "lf": lf, "rf": rf, "sl": sl, "sr": sr})
    if not rows:
        return None
    lo = min(min(r["lf"] for r in rows), min(r["rf"] for r in rows))
    lift = max(max(r["lf"] for r in rows), max(r["rf"] for r in rows)) - lo
    planted = sum(1 for r in rows if (r["lf"] - lo) < 0.12 or (r["rf"] - lo) < 0.12)
    speed = sum(r["v"] for r in rows) / len(rows)
    stance = [r["sl"] if r["lf"] <= r["rf"] else r["sr"] for r in rows]
    slip = sum(stance) / len(stance)
    return {"speed": round(speed, 1), "lift": round(lift, 2), "planted": round(planted / len(rows), 2),
            "stanceSlip": round(slip, 1), "stanceShare": round(slip / speed, 2) if speed > 0.5 else None}


# The first lane of a session starts the humanoid. Without it every later hold read 0.0 to 0.2 studs a second
# while the pose still swung, and the same holds read 18.0 once this warm-up had run.
WARM = """
local ch = game:GetService("Players").LocalPlayer.Character
local hum = ch:FindFirstChildOfClass("Humanoid")
local root = ch.HumanoidRootPart
hum:MoveTo(root.Position) task.wait(0.5)
local p0 = root.Position
for i = 1, 40 do
	hum.WalkSpeed = 18
	hum:MoveTo(root.Position + Vector3.new(0, 0, -80))
	task.wait()
end
hum:MoveTo(root.Position)
task.wait(0.6)
return string.format("%.1f", (p0 - root.Position).Magnitude)
"""


def parse(text):
    rows = []
    for item in text.strip().split(";"):
        p = item.split("|")
        if len(p) != 6:
            continue
        rows.append({"dir": p[0], "faceVsTravel": float(p[1]), "lift": float(p[2]),
                     "hipSwing": float(p[3]), "heading": p[4], "speed": float(p[5])})
    return rows


def camera(hold_read):
    x, z, y, speed = (float(v) for v in hold_read.split("|"))
    p = deploy.luau("""
local ch = game:GetService("Players").LocalPlayer.Character
local hrp = ch.HumanoidRootPart
local v = hrp.AssemblyLinearVelocity * Vector3.new(1, 0, 1)
-- the capture takes about a second, so the camera is put where the body will be then
local ahead = hrp.Position + v.Unit * (v.Magnitude * 0.7) * ((v.Magnitude > 0.5) and 1 or 0)
local look = ahead + Vector3.new(0, 0.2, 0)
local eye = look - hrp.CFrame.LookVector * 6 + hrp.CFrame.RightVector * 7 + Vector3.new(0, 1.2, 0)
return string.format("%.2f %.2f %.2f %.2f %.2f %.2f", eye.X, eye.Y, eye.Z, look.X, look.Y, look.Z)
""", "Client").strip().split()
    try:
        return [float(v) for v in p]
    except ValueError:
        return [0.0, 312.0, 40.0, 0.0, 310.0, 0.0]


def still(name, eye_look):
    ex, ey, ez, lx, ly, lz = eye_look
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
    print("setup:", deploy.luau(SETUP, "Client").strip()[:20])
    print("warm:", deploy.luau(WARM, "Client").strip()[:8])
    print("walk18:", json.dumps(walk_summary(deploy.luau(WALK, "Client", timeout=120))))
    for row in parse(deploy.luau(EIGHT, "Client", timeout=240)):
        print(json.dumps(row))
    for name, dx, dz in (("forward-left", -1, -1), ("right-strafe", 1, 0)):
        code = START_HOLD.replace("DX", str(dx)).replace("DZ", str(dz))
        read = deploy.luau(code, "Client", timeout=60).strip()
        print(name, "hold:", read[:40])
        print(name, "still:", still(name + "-198", camera(read)))
        deploy.luau(STOP_HOLD, "Client")
        time.sleep(0.6)
    deploy.luau('local p = workspace:FindFirstChild("HG_TestRunway") if p then p:Destroy() end return "ok"', "Client")
    deploy.call("start_stop_play", 120, is_start=False)
    time.sleep(2)
    print("mode:", deploy.mode())


if __name__ == "__main__":
    main()
