"""A reliable test lane: reset, hold a true speed, sample only while the speed is held, and void bad runs.

The lane is a `Heartbeat` connection kept in `_G.HGLane`, not a thread loop, so the lane keeps running after the
chunk that started it returns. A run that does not hold the lane speed for a full second returns VOID, and no
number is taken from it.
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
OUT = Path("captures/lane-2026-12-14")

PLATFORM = """
local ch = game:GetService("Players").LocalPlayer.Character
local r = ch:WaitForChild("HumanoidRootPart")
local old = workspace:FindFirstChild("HG_TestRunway")
if old then old:Destroy() end
local plat = Instance.new("Part")
plat.Name = "HG_TestRunway" plat.Size = Vector3.new(1600, 4, 1600) plat.Anchored = true
plat.Position = Vector3.new(0, 300, 0) plat.Parent = workspace
workspace.CurrentCamera.CFrame = CFrame.lookAt(Vector3.new(0, 312, 40), Vector3.new(0, 310, 0))
task.wait(1)
return "platform"
"""

RESET = """
if _G.HGLane and _G.HGLane.connection then _G.HGLane.connection:Disconnect() end
_G.HGLane = nil
local ch = game:GetService("Players").LocalPlayer.Character
local hum = ch:FindFirstChildOfClass("Humanoid")
local root = ch.HumanoidRootPart
hum:MoveTo(root.Position)
hum.WalkSpeed = 0
task.wait(0.4)
local plat = workspace:FindFirstChild("HG_TestRunway")
local y = plat and plat.Position.Y + 3 or 300
ch:PivotTo(CFrame.new(0, y, 0) * CFrame.Angles(0, 0, 0))
root.AssemblyLinearVelocity = Vector3.zero
root.AssemblyAngularVelocity = Vector3.zero
task.wait(0.8)
local function tilt() return math.deg(math.acos(math.clamp(ch.LowerTorso.CFrame.UpVector:Dot(Vector3.yAxis), -1, 1))) end
return string.format("%.1f|%.1f|%.0f", root.Position.Y, hum.WalkSpeed, tilt())
"""

START = """
local ch = game:GetService("Players").LocalPlayer.Character
local hum = ch:FindFirstChildOfClass("Humanoid")
local root = ch.HumanoidRootPart
local unit = Vector3.new(DX, 0, DZ).Unit
_G.HGLane = { unit = unit, speed = SPEEDVAL, t0 = os.clock() }
local lane = _G.HGLane
lane.connection = game:GetService("RunService").Heartbeat:Connect(function()
	if not hum.Parent then return end
	hum.WalkSpeed = lane.speed
	hum:MoveTo(root.Position + lane.unit * 60)
end)
return "lane"
"""

WAIT = """
local ch = game:GetService("Players").LocalPlayer.Character
local root = ch.HumanoidRootPart
local want = WANT
local held, t0 = 0, os.clock()
while os.clock() - t0 < 6 do
	task.wait(0.05)
	local v = (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude
	if v >= want - 0.6 then
		held = held + 0.05
		if held >= 1.0 then
			return string.format("OK|%.1f", v)
		end
	else
		held = 0
	end
end
return string.format("VOID|%.1f", (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude)
"""

SAMPLE = """
local ch = game:GetService("Players").LocalPlayer.Character
local root = ch.HumanoidRootPart
local rows = {}
local lastL, lastR, lastT = nil, nil, os.clock()
for i = 1, 40 do
	task.wait(0.02)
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
	local v = (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1))
	local look = root.CFrame.LookVector
	local facing = math.deg(math.atan2(-look.X, -look.Z))
	local travel = v.Magnitude > 0.1 and math.deg(math.atan2(-v.X, -v.Z)) or facing
	local hip = math.deg(select(1, ch.LeftUpperLeg:FindFirstChild("LeftHip").Transform:ToEulerAnglesXYZ()))
	local tilt = math.deg(math.acos(math.clamp(ch.LowerTorso.CFrame.UpVector:Dot(Vector3.yAxis), -1, 1)))
	table.insert(rows, string.format("%.2f|%.3f|%.3f|%.2f|%.2f|%.1f|%.1f|%.1f|%s", v.Magnitude, lf.Y, rf.Y, slipL, slipR,
		hip, tilt, math.abs((facing - travel + 180) % 360 - 180), tostring(ch:GetAttribute("HG_Heading"))))
end
return table.concat(rows, ";")
"""

STOP = """
if _G.HGLane and _G.HGLane.connection then _G.HGLane.connection:Disconnect() end
_G.HGLane = nil
local ch = game:GetService("Players").LocalPlayer.Character
local root = ch.HumanoidRootPart
ch.Humanoid:MoveTo(root.Position)
return "stopped"
"""

SPEED = """
local root = game:GetService("Players").LocalPlayer.Character.HumanoidRootPart
return string.format("%.1f", (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude)
"""


def summarize(text, want):
    rows = []
    for item in text.strip().split(";"):
        p = item.split("|")
        if len(p) != 9:
            continue
        rows.append({"v": float(p[0]), "lf": float(p[1]), "rf": float(p[2]), "sl": float(p[3]),
                     "sr": float(p[4]), "hip": float(p[5]), "tilt": float(p[6]),
                     "face": float(p[7]), "heading": p[8]})
    if len(rows) < 10:
        return {"void": "short sample"}
    speeds = [r["v"] for r in rows]
    if min(speeds) < want - 1.0:
        return {"void": "speed fell to %.1f" % min(speeds)}
    lo = min(min(r["lf"] for r in rows), min(r["rf"] for r in rows))
    lift = max(max(r["lf"] for r in rows), max(r["rf"] for r in rows)) - lo
    planted = sum(1 for r in rows if (r["lf"] - lo) < 0.12 or (r["rf"] - lo) < 0.12)
    stance = [r["sl"] if r["lf"] <= r["rf"] else r["sr"] for r in rows]
    slip = sum(stance) / len(stance)
    speed = sum(speeds) / len(speeds)
    hips = [r["hip"] for r in rows]
    return {
        "speed": round(speed, 1),
        "lift": round(lift, 2),
        "planted": round(planted / len(rows), 2),
        "downFootSpeed": round(slip, 1),
        "downFootShare": round(slip / speed, 2),
        "hipSwing": round(max(hips) - min(hips), 1),
        "tilt": round(sum(r["tilt"] for r in rows) / len(rows), 1),
        "faceVsTravel": round(max(r["face"] for r in rows), 1),
        "heading": rows[-1]["heading"],
    }


def luau(code, timeout=120):
    return deploy.luau(code, "Client", timeout=timeout)


def reset():
    return luau(RESET)


def lane(dx, dz, speed, label=""):
    luau(START.replace("DX", str(dx)).replace("DZ", str(dz)).replace("SPEEDVAL", str(speed)))
    got = luau(WAIT.replace("WANT", str(speed))).strip()
    if not got.startswith("OK"):
        luau(STOP)
        return "VOID (lane %s)" % got
    return got


def measure(dx, dz, speed):
    reset()
    got = lane(dx, dz, speed)
    if got.startswith("VOID"):
        return {"void": got}
    out = summarize(luau(SAMPLE, timeout=120), speed)
    luau(STOP)
    return out


def still(name, dx, dz, speed):
    """Capture while the lane runs, and report the speed read just before and after the capture."""
    reset()
    got = lane(dx, dz, speed)
    if got.startswith("VOID"):
        return {"void": got}
    before = luau(SPEED).strip()
    cam = luau("""
local ch = game:GetService("Players").LocalPlayer.Character
local root = ch.HumanoidRootPart
local v = root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)
-- The camera sits on the line the body travels and looks far along it, so the body stays in frame while the
-- capture runs. The first try aimed at a guessed point and the body walked out of shot.
local dir = v.Magnitude > 0.5 and v.Unit or root.CFrame.LookVector
local eye = root.Position - dir * 26 + root.CFrame.RightVector * 9 + Vector3.new(0, 5.0, 0)
local look = root.Position + dir * 18 + Vector3.new(0, 0.5, 0)
return string.format("%.2f %.2f %.2f %.2f %.2f %.2f", eye.X, eye.Y, eye.Z, look.X, look.Y, look.Z)
""").strip().split()
    ex, ey, ez, lx, ly, lz = (float(v) for v in cam)
    res = B.rpc(deploy.bridge_url(), os.environ["ROBLOX_MCP_BRIDGE_TOKEN"], "tools/call",
                {"name": "screen_capture", "arguments": {
                    "capture_id": "D" + name, "studio_id": SID,
                    "camera_position": [ex, ey, ez], "look_at_position": [lx, ly, lz]}}, 150)
    after = luau(SPEED).strip()
    OUT.mkdir(parents=True, exist_ok=True)
    path = None
    for c in res.get("content", []):
        blob = c.get("data") if c.get("type") == "image" else (c.get("resource") or {}).get("blob")
        if blob:
            (OUT / (name + ".png")).write_bytes(base64.b64decode(blob))
            path = str(OUT / (name + ".png"))
            break
    luau(STOP)
    return {"still": path, "speedBefore": before, "speedAfter": after}


def start_play():
    deploy.ensure_edit()
    if deploy.mode() == "Play":
        deploy.call("start_stop_play", 120, is_start=False)
        time.sleep(2)
    deploy.call("start_stop_play", 120, is_start=True)
    time.sleep(16)
    print("platform:", luau(PLATFORM).strip()[:20])
    print("reset:", reset().strip()[:30])


def stop_play():
    luau('local p = workspace:FindFirstChild("HG_TestRunway") if p then p:Destroy() end return "ok"')
    deploy.call("start_stop_play", 120, is_start=False)
    time.sleep(2)


def main():
    start_play()
    print("walk18:", json.dumps(measure(0, -1, 18)))
    print("forwardLeft:", json.dumps(measure(-1, -1, 18)))
    stop_play()
    print("mode:", deploy.mode())


if __name__ == "__main__":
    main()
