"""Read idle, walk 18 and sprint 26 from one Play run.

For each held speed it reports: the torso's angle from upright, the largest knee angle,
the foot lift (how far each foot leaves its lowest point) and the planted-foot ratio
(the share of samples where a foot is on the ground), plus the settled speed.
"""
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, "tools")
sys.path.insert(0, "scripts")
import deploy  # noqa: E402

RUNWAY = """
local ch = game:GetService("Players").LocalPlayer.Character
local r = ch.HumanoidRootPart
local old = workspace:FindFirstChild("HG_TestRunway")
if old then old:Destroy() end
local plat = Instance.new("Part")
plat.Name = "HG_TestRunway"
plat.Size = Vector3.new(1600, 4, 1600)
plat.Anchored = true
plat.Material = Enum.Material.Grass
plat.Color = Color3.fromRGB(96, 140, 74)
plat.Position = Vector3.new(0, r.Position.Y - 6, 600)
plat.Parent = workspace
ch:PivotTo(CFrame.new(0, plat.Position.Y + 6, 600))
workspace.CurrentCamera.CFrame = CFrame.lookAt(Vector3.new(0, 12, 640), Vector3.new(0, 12, 600))
return "runway ready"
"""

# `Humanoid:Move` no longer holds against the player input module (measured: MoveDirection 0.00, speed 0.0).
# `MoveTo` re-issued every frame does hold a true lane: measured 18.0 studs a second.
HOLD = """
local hum = game:GetService("Players").LocalPlayer.Character:FindFirstChildOfClass("Humanoid")
hum.WalkSpeed = %d
local dir = Vector3.new(%f, 0, %f)
task.spawn(function()
	for i = 1, 400 do
		local r = hum.Parent and hum.Parent:FindFirstChild("HumanoidRootPart")
		if not r then return end
		hum.WalkSpeed = %d
		hum:MoveTo(r.Position + dir * 80)
		task.wait()
	end
end)
return "hold %d"
"""

RELEASE = """
local hum = game:GetService("Players").LocalPlayer.Character:FindFirstChildOfClass("Humanoid")
hum:Move(Vector3.zero, false)
return "released"
"""

SAMPLE = """
local ch = game:GetService("Players").LocalPlayer.Character
local hum = ch:FindFirstChildOfClass("Humanoid")
local function tilt(p) return math.deg(math.acos(math.clamp(p.CFrame.UpVector:Dot(Vector3.yAxis), -1, 1))) end
local function euler(name, joint) return math.deg(joint.Transform:ToEulerAnglesXYZ()) end
local rows = {}
for i = 1, 30 do
	local v = (ch.HumanoidRootPart.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude
	local lf = ch.LeftFoot.Position.Y
	local rf = ch.RightFoot.Position.Y
	table.insert(rows, {
		v = v,
		tilt = tilt(ch.LowerTorso),
		kneeL = math.abs(euler("LeftKnee", ch.LeftLowerLeg:FindFirstChild("LeftKnee"))),
		kneeR = math.abs(euler("RightKnee", ch.RightLowerLeg:FindFirstChild("RightKnee"))),
		lf = lf, rf = rf,
		head = ch.Head.Position.Y,
	})
	task.wait(0.04)
end
local out = {}
for _, row in ipairs(rows) do
	table.insert(out, string.format("%.2f|%.1f|%.1f|%.1f|%.3f|%.3f|%.2f", row.v, row.tilt, row.kneeL, row.kneeR, row.lf, row.rf, row.head))
end
return table.concat(out, ";")
"""


def parse(text):
    rows = []
    for item in text.strip().split(";"):
        parts = item.split("|")
        if len(parts) != 7:
            continue
        v, tilt, kl, kr, lf, rf, head = (float(p) for p in parts)
        rows.append({"v": v, "tilt": tilt, "knee": max(kl, kr), "lf": lf, "rf": rf, "head": head})
    if not rows:
        return None
    speeds = [r["v"] for r in rows]
    tilts = [r["tilt"] for r in rows]
    knees = [r["knee"] for r in rows]
    lo_l = min(r["lf"] for r in rows)
    lo_r = min(r["rf"] for r in rows)
    lift_l = max(r["lf"] for r in rows) - lo_l
    lift_r = max(r["rf"] for r in rows) - lo_r
    planted = sum(1 for r in rows if (r["lf"] - lo_l) < 0.05 or (r["rf"] - lo_r) < 0.05)
    return {
        "speed": round(sum(speeds) / len(speeds), 2),
        "tilt": round(sum(tilts) / len(tilts), 1),
        "knee": round(max(knees)),
        "liftL": round(lift_l, 2),
        "liftR": round(lift_r, 2),
        "planted": round(planted / len(rows), 2),
        "headOverFeet": round(rows[0]["head"] - min(lo_l, lo_r), 2),
    }


def main():
    deploy.ensure_edit()
    if deploy.mode() == "Play":
        deploy.call("start_stop_play", 120, is_start=False)
        time.sleep(2)
    deploy.call("start_stop_play", 120, is_start=True)
    time.sleep(16)
    print("runway:", deploy.luau(RUNWAY, "Client").strip()[:40])
    time.sleep(3)
    print("idle:", json.dumps(parse(deploy.luau(SAMPLE, "Client"))))
    print("idle2:", json.dumps(parse(deploy.luau(SAMPLE, "Client"))))
    for speed in (18, 26):
        deploy.luau(HOLD % (speed, 0, -1, speed, speed), "Client")
        time.sleep(2.5)
        print("%d:" % speed, json.dumps(parse(deploy.luau(SAMPLE, "Client"))))
        deploy.luau(RELEASE, "Client")
        time.sleep(0.6)
    print("cleanup:", deploy.luau(
        'local p = workspace:FindFirstChild("HG_TestRunway") if p then p:Destroy() end return "removed"',
        "Client").strip())
    deploy.call("start_stop_play", 120, is_start=False)
    time.sleep(2)
    print("mode:", deploy.mode())


if __name__ == "__main__":
    main()
