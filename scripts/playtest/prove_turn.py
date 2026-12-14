"""One Play run: idle / walk 18 / sprint 26 numbers, then the turn to travel for a strafe and a back-pedal.

A platform in empty sky is used: the runway at z=600 in a previous run stood on world geometry and read
speed 0.09 with a 21 degree torso tilt, which was the ground, not the movement.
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

PLATFORM = """
local ch = game:GetService("Players").LocalPlayer.Character
local r = ch.HumanoidRootPart
local old = workspace:FindFirstChild("HG_TestRunway")
if old then old:Destroy() end
local plat = Instance.new("Part")
plat.Name = "HG_TestRunway" plat.Size = Vector3.new(1600, 4, 1600) plat.Anchored = true
plat.Position = Vector3.new(0, 300, 0) plat.Parent = workspace
ch:PivotTo(CFrame.new(0, 306, 0))
workspace.CurrentCamera.CFrame = CFrame.lookAt(Vector3.new(0, 312, 40), Vector3.new(0, 310, 0))
return "platform"
"""

HOLD = """
local hum = game:GetService("Players").LocalPlayer.Character:FindFirstChildOfClass("Humanoid")
local dir = Vector3.new(%f, 0, %f)
local frames = %d
task.spawn(function()
	for i = 1, frames do
		local r = hum.Parent and hum.Parent:FindFirstChild("HumanoidRootPart")
		if not r then return end
		hum.WalkSpeed = %d
		hum:MoveTo(r.Position + dir * 80)
		task.wait()
	end
end)
return "hold"
"""

SAMPLE = """
local ch = game:GetService("Players").LocalPlayer.Character
local rows = {}
for i = 1, 30 do
	local v = (ch.HumanoidRootPart.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude
	local kl = math.deg(math.abs(select(1, ch.LeftLowerLeg:FindFirstChild("LeftKnee").Transform:ToEulerAnglesXYZ())))
	local kr = math.deg(math.abs(select(1, ch.RightLowerLeg:FindFirstChild("RightKnee").Transform:ToEulerAnglesXYZ())))
	table.insert(rows, string.format("%.2f|%.3f|%.3f|%.1f|%.1f", v, ch.LeftFoot.Position.Y, ch.RightFoot.Position.Y,
		math.max(kl, kr), math.deg(math.acos(math.clamp(ch.LowerTorso.CFrame.UpVector:Dot(Vector3.yAxis), -1, 1)))))
	task.wait(0.04)
end
return table.concat(rows, ";")
"""

ANGLE = """
local ch = game:GetService("Players").LocalPlayer.Character
local v = ch.HumanoidRootPart.AssemblyLinearVelocity
local flat = Vector3.new(v.X, 0, v.Z)
local travel = math.deg(math.atan2(-flat.X, -flat.Z))
local look = ch.HumanoidRootPart.CFrame.LookVector
local facing = math.deg(math.atan2(-look.X, -look.Z))
local diff = math.abs((facing - travel + 180) % 360 - 180)
local hip = math.deg(select(1, ch.LeftUpperLeg:FindFirstChild("LeftHip").Transform:ToEulerAnglesXYZ()))
return string.format("%.1f|%.1f|%.1f|%.1f|%.1f", diff, facing, travel, flat.Magnitude, hip)
"""


def parse(text):
    rows = []
    for item in text.strip().split(";"):
        p = item.split("|")
        if len(p) != 5:
            continue
        v, lf, rf, knee, tilt = (float(x) for x in p)
        rows.append({"v": v, "lf": lf, "rf": rf, "knee": knee, "tilt": tilt})
    if not rows:
        return None
    lo_l = min(r["lf"] for r in rows)
    lo_r = min(r["rf"] for r in rows)
    planted = sum(1 for r in rows if (r["lf"] - lo_l) < 0.05 or (r["rf"] - lo_r) < 0.05)
    return {
        "v": round(sum(r["v"] for r in rows) / len(rows), 1),
        "tilt": round(sum(r["tilt"] for r in rows) / len(rows), 1),
        "knee": round(max(r["knee"] for r in rows)),
        "liftL": round(max(r["lf"] for r in rows) - lo_l, 2),
        "liftR": round(max(r["rf"] for r in rows) - lo_r, 2),
        "planted": round(planted / len(rows), 2),
    }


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
        blob = None
        if c.get("type") == "image":
            blob = c.get("data")
        elif c.get("type") == "resource":
            blob = (c.get("resource") or {}).get("blob")
        if blob:
            (OUT / (name + ".png")).write_bytes(base64.b64decode(blob))
            return str(OUT / (name + ".png"))
    return "no image " + json.dumps(res)[:80]


def main():
    deploy.ensure_edit()
    if deploy.mode() == "Play":
        deploy.call("start_stop_play", 120, is_start=False)
        time.sleep(2)
    deploy.call("start_stop_play", 120, is_start=True)
    time.sleep(16)
    print("platform:", deploy.luau(PLATFORM, "Client").strip()[:40])
    time.sleep(2.5)
    print("idle:", json.dumps(parse(deploy.luau(SAMPLE, "Client"))))
    for speed in (18, 26):
        deploy.luau(HOLD % (0, -1, 150, speed), "Client")
        time.sleep(2.0)
        print("hold %d:" % speed, json.dumps(parse(deploy.luau(SAMPLE, "Client"))))
        deploy.luau('local h = game:GetService("Players").LocalPlayer.Character:FindFirstChildOfClass("Humanoid") h:MoveTo(h.Parent.HumanoidRootPart.Position) return "stop"', "Client")
        time.sleep(0.8)
    # turn proof: right strafe, then back-pedal, each held half a second
    for label, dx, dz in (("strafe-right", 1, 0), ("backpedal", 0, 1)):
        deploy.luau(HOLD % (dx, dz, 60, 18), "Client")
        marks = []
        t0 = time.time()
        for moment in (0.12, 0.25, 0.5):
            time.sleep(max(0.0, t0 + moment - time.time()))
            marks.append((moment, deploy.luau(ANGLE, "Client").strip()[:40]))
        print(label, ["%.2fs angle %s" % (m, a.split("|")[0]) for m, a in marks])
        print("  still:", still(label + "-197"))
        deploy.luau('local h = game:GetService("Players").LocalPlayer.Character:FindFirstChildOfClass("Humanoid") h:MoveTo(h.Parent.HumanoidRootPart.Position) return "stop"', "Client")
        time.sleep(0.6)
        print("  released:", deploy.luau(ANGLE, "Client").strip()[:24])
    deploy.luau('local p = workspace:FindFirstChild("HG_TestRunway") if p then p:Destroy() end return "ok"', "Client")
    deploy.call("start_stop_play", 120, is_start=False)
    time.sleep(2)
    print("mode:", deploy.mode())


if __name__ == "__main__":
    main()
