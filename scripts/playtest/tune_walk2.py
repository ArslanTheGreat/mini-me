"""Probe one walk setting at a held 18 studs: lift, planted share and stance slip.

Each probe is one Luau chunk that drives the lane itself and samples inside the same chunk. A spawned driver
loop read 0.1 studs a second; an inline loop held 18.0.
"""
import json
import sys
import time

sys.path.insert(0, "tools")
sys.path.insert(0, "scripts")
import deploy  # noqa: E402

SETUP = """
local ch = game:GetService("Players").LocalPlayer.Character
local r = ch:WaitForChild("HumanoidRootPart")
local old = workspace:FindFirstChild("HG_TestRunway")
if old then old:Destroy() end
local plat = Instance.new("Part")
plat.Name = "HG_TestRunway" plat.Size = Vector3.new(1600, 4, 1600) plat.Anchored = true
plat.Position = Vector3.new(0, 300, 0) plat.Parent = workspace
ch:PivotTo(CFrame.new(0, 306, 0) * CFrame.Angles(0, 0, 0))
task.wait(2)
return "ready"
"""

PROBE = """
local KNEE = __KNEE__
local HIPD = __HIP__
local CYCLE = __CYCLE__
local SPEED = __SPEED__
local ch = game:GetService("Players").LocalPlayer.Character
local hum = ch:FindFirstChildOfClass("Humanoid")
local root = ch.HumanoidRootPart
local MoveClip = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("MoveClip"))
MoveClip.NUMBERS.walk.knee = KNEE
MoveClip.NUMBERS.walk.hip = HIPD
MoveClip.CYCLE.walk = CYCLE
local dir = Vector3.new(0, 0, -1)
local function lane(frames)
	for i = 1, frames do
		hum.WalkSpeed = SPEED
		hum:MoveTo(root.Position + dir * 80)
		task.wait()
	end
end
lane(60)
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
	local v = (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude
	local hipDeg = math.deg(math.abs(select(1, ch.LeftUpperLeg:FindFirstChild("LeftHip").Transform:ToEulerAnglesXYZ())))
	local kneeDeg = math.deg(math.abs(select(1, ch.LeftLowerLeg:FindFirstChild("LeftKnee").Transform:ToEulerAnglesXYZ())))
	local tilt = math.deg(math.acos(math.clamp(ch.LowerTorso.CFrame.UpVector:Dot(Vector3.yAxis), -1, 1)))
	table.insert(rows, string.format("%.2f|%.3f|%.3f|%.2f|%.2f|%.1f|%.1f|%.1f", v, lf.Y, rf.Y, slipL, slipR, hipDeg, kneeDeg, tilt))
end
lane(1)
return table.concat(rows, ";")
"""


def probe(knee, hip, cycle, speed=18):
    code = (PROBE.replace("__KNEE__", str(knee)).replace("__HIP__", str(hip))
            .replace("__CYCLE__", str(cycle)).replace("__SPEED__", str(speed)))
    return deploy.luau(code, "Client", timeout=120)


def summarize(text):
    rows = []
    for item in text.strip().split(";"):
        p = item.split("|")
        if len(p) != 8:
            continue
        v, lf, rf, sl, sr, hip, knee, tilt = (float(x) for x in p)
        rows.append({"v": v, "lf": lf, "rf": rf, "sl": sl, "sr": sr, "hip": hip, "knee": knee, "tilt": tilt})
    if not rows:
        return None
    lo = min(min(r["lf"] for r in rows), min(r["rf"] for r in rows))
    lift = max(max(r["lf"] for r in rows), max(r["rf"] for r in rows)) - lo
    planted = sum(1 for r in rows if (r["lf"] - lo) < 0.12 or (r["rf"] - lo) < 0.12)
    speed = sum(r["v"] for r in rows) / len(rows)
    stance = [r["sl"] if r["lf"] <= r["rf"] else r["sr"] for r in rows]
    slip = sum(stance) / len(stance)
    return {
        "speed": round(speed, 1),
        "lift": round(lift, 2),
        "planted": round(planted / len(rows), 2),
        "stanceSlip": round(slip, 1),
        "stanceShare": round(slip / speed, 2) if speed > 0.5 else None,
        "hip": round(max(r["hip"] for r in rows)),
        "knee": round(max(r["knee"] for r in rows)),
        "tilt": round(sum(r["tilt"] for r in rows) / len(rows), 1),
    }


def start_play():
    deploy.ensure_edit()
    if deploy.mode() == "Play":
        deploy.call("start_stop_play", 120, is_start=False)
        time.sleep(2)
    deploy.call("start_stop_play", 120, is_start=True)
    time.sleep(16)


def stop_play():
    deploy.luau('local p = workspace:FindFirstChild("HG_TestRunway") if p then p:Destroy() end return "ok"', "Client")
    deploy.call("start_stop_play", 120, is_start=False)
    time.sleep(2)


def main():
    configs = [(45, 14, 0.8), (60, 14, 0.8), (60, 30, 0.8), (75, 45, 0.8)]
    for round_index in range(2):
        batch = configs[round_index * 2:(round_index + 1) * 2]
        if not batch:
            break
        start_play()
        print("setup:", deploy.luau(SETUP, "Client").strip()[:20])
        for knee, hip, cycle in batch:
            print("%d/%d/%s" % (knee, hip, cycle), json.dumps(summarize(probe(knee, hip, cycle))))
        stop_play()
    print("mode:", deploy.mode())


if __name__ == "__main__":
    main()
