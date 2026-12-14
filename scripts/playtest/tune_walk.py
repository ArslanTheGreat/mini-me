"""Sweep the walk's knee and hip at a held 18 studs and read what the foot does.

For each pair it reports the foot lift, the planted share (a foot on the ground) and the stance slip:
how fast the low foot moves backward over the body, as a share of the ground speed. A share of 1.0 means
the planted foot keeps up with the ground. Everything is read inside one Luau chunk, because a Python sleep
between chunks let the character die and read a fallen body.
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
workspace.CurrentCamera.CFrame = CFrame.lookAt(Vector3.new(0, 312, 40), Vector3.new(0, 310, 0))
task.wait(2)
return "ready"
"""

SWEEP = """
local ch = game:GetService("Players").LocalPlayer.Character
local hum = ch:FindFirstChildOfClass("Humanoid")
local root = ch.HumanoidRootPart
local MoveClip = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("MoveClip"))
local knee = ch.LeftLowerLeg:FindFirstChild("LeftKnee")
local hip = ch.LeftUpperLeg:FindFirstChild("LeftHip")
local dir = Vector3.new(0, 0, -1)
local alive = true
task.spawn(function()
	for i = 1, 600 do
		if not alive or not hum.Parent then return end
		hum.WalkSpeed = 18
		hum:MoveTo(root.Position + dir * 80)
		task.wait()
	end
end)

local function read(kneeDeg, hipDeg, cycle, tag)
	MoveClip.NUMBERS.walk.knee = kneeDeg
	MoveClip.NUMBERS.walk.hip = hipDeg
	if cycle > 0 then MoveClip.CYCLE.walk = cycle end
	task.wait(1.2)
	local rows = {}
	local lastL, lastR, lastT = nil, nil, os.clock()
	local swings, lifts = {}, {}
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
		local slipL, slipR = 0, 0
		if lastL then slipL = (relL - lastL).Magnitude / dt end
		if lastR then slipR = (relR - lastR).Magnitude / dt end
		lastL, lastR = relL, relR
		local v = (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude
		table.insert(rows, string.format("%.2f|%.3f|%.3f|%.2f|%.2f|%.1f", v, lf.Y, rf.Y, slipL, slipR,
			math.deg(math.abs(select(1, hip.Transform:ToEulerAnglesXYZ())))))
		table.insert(lifts, math.deg(math.abs(select(1, knee.Transform:ToEulerAnglesXYZ()))))
	end
	return tag .. ":" .. table.concat(rows, ";")
end

local out = {}
for _, cfg in ipairs({
	{ 30, 14, 0.8 }, { 45, 14, 0.8 }, { 60, 14, 0.8 }, { 60, 24, 0.8 },
	{ 60, 34, 0.8 }, { 60, 40, 0.6 }, { 75, 40, 0.55 },
}) do
	table.insert(out, read(cfg[1], cfg[2], cfg[3], cfg[1] .. "/" .. cfg[2] .. "/" .. cfg[3]))
end
alive = false
hum:MoveTo(root.Position)
return table.concat(out, " || ")
"""


def parse(text):
    out = {}
    for block in text.strip().split(" || "):
        tag, _, body = block.partition(":")
        rows = []
        for item in body.strip().split(";"):
            p = item.split("|")
            if len(p) != 6:
                continue
            v, lf, rf, sl, sr, hip = (float(x) for x in p)
            rows.append({"v": v, "lf": lf, "rf": rf, "sl": sl, "sr": sr, "hip": hip})
        if not rows:
            continue
        lo = min(min(r["lf"] for r in rows), min(r["rf"] for r in rows))
        lift = max(max(r["lf"] for r in rows), max(r["rf"] for r in rows)) - lo
        planted = sum(1 for r in rows if (r["lf"] - lo) < 0.12 or (r["rf"] - lo) < 0.12)
        speed = sum(r["v"] for r in rows) / len(rows)
        stance = [r["sl"] if r["lf"] <= r["rf"] else r["sr"] for r in rows]
        slip = sum(stance) / len(stance)
        out[tag] = {
            "speed": round(speed, 1),
            "lift": round(lift, 2),
            "planted": round(planted / len(rows), 2),
            "stanceSlip": round(slip, 1),
            "stanceShare": round(slip / speed, 2) if speed > 0.5 else None,
            "hip": round(max(r["hip"] for r in rows)),
        }
    return out


def main():
    deploy.ensure_edit()
    if deploy.mode() == "Play":
        deploy.call("start_stop_play", 120, is_start=False)
        time.sleep(2)
    deploy.call("start_stop_play", 120, is_start=True)
    time.sleep(16)
    print("setup:", deploy.luau(SETUP, "Client").strip()[:30])
    result = parse(deploy.luau(SWEEP, "Client", timeout=240))
    for tag, row in result.items():
        print(tag, json.dumps(row))
    deploy.luau('local p = workspace:FindFirstChild("HG_TestRunway") if p then p:Destroy() end return "ok"', "Client")
    deploy.call("start_stop_play", 120, is_start=False)
    time.sleep(2)
    print("mode:", deploy.mode())


if __name__ == "__main__":
    main()
