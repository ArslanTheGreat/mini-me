"""Sweep the knee number at a held speed and read the foot lift, so the numbers the `C1` fix moved
can be put back without guessing."""
import json
import sys
import time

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
plat.Position = Vector3.new(0, r.Position.Y - 6, 600)
plat.Parent = workspace
ch:PivotTo(CFrame.new(0, plat.Position.Y + 6, 600 - 40))
workspace.CurrentCamera.CFrame = CFrame.lookAt(Vector3.new(0, 12, 640), Vector3.new(0, 12, 600))
return "runway ready"
"""

SET_KNEE = """
local MoveClip = require(game:GetService("ReplicatedStorage"):WaitForChild("Shared"):WaitForChild("MoveClip"))
MoveClip.NUMBERS.%s.knee = %d
return "knee " .. %d
"""

HOLD = """
local hum = game:GetService("Players").LocalPlayer.Character:FindFirstChildOfClass("Humanoid")
local dir = Vector3.new(0, 0, -1)
task.spawn(function()
	for i = 1, 400 do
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
	table.insert(rows, string.format("%.2f|%.3f|%.3f|%.1f", v, ch.LeftFoot.Position.Y, ch.RightFoot.Position.Y, math.max(kl, kr)))
	task.wait(0.04)
end
return table.concat(rows, ";")
"""


def parse(text):
    rows = []
    for item in text.strip().split(";"):
        parts = item.split("|")
        if len(parts) != 4:
            continue
        v, lf, rf, knee = (float(p) for p in parts)
        rows.append((v, lf, rf, knee))
    if not rows:
        return None
    lo_l = min(r[1] for r in rows)
    lo_r = min(r[2] for r in rows)
    travel_l = max(r[1] for r in rows) - lo_l
    travel_r = max(r[2] for r in rows) - lo_r
    planted = sum(1 for r in rows if (r[1] - lo_l) < 0.05 or (r[2] - lo_r) < 0.05)
    return {
        "v": round(sum(r[0] for r in rows) / len(rows), 1),
        "lift": round(max(travel_l, travel_r), 2),
        "planted": round(planted / len(rows), 2),
        "knee": round(max(r[3] for r in rows)),
    }


def hold(speed):
    deploy.luau(HOLD % speed, "Client")
    time.sleep(2.0)


def main():
    deploy.ensure_edit()
    if deploy.mode() == "Play":
        deploy.call("start_stop_play", 120, is_start=False)
        time.sleep(2)
    deploy.call("start_stop_play", 120, is_start=True)
    time.sleep(16)
    print("runway:", deploy.luau(RUNWAY, "Client").strip()[:40])
    time.sleep(3)
    for state, speed, options in (("walk", 18, (18, 30, 40, 50)), ("run", 26, (55, 45, 40))):
        hold(speed)
        for knee in options:
            deploy.luau(SET_KNEE % (state, knee, knee), "Client")
            time.sleep(0.8)
            print("%s knee %d:" % (state, knee), json.dumps(parse(deploy.luau(SAMPLE, "Client"))))
        deploy.luau('local h = game:GetService("Players").LocalPlayer.Character:FindFirstChildOfClass("Humanoid") h:MoveTo(h.Parent.HumanoidRootPart.Position) return "stop"', "Client")
        time.sleep(0.8)
    print("cleanup:", deploy.luau(
        'local p = workspace:FindFirstChild("HG_TestRunway") if p then p:Destroy() end return "removed"',
        "Client").strip())
    deploy.call("start_stop_play", 120, is_start=False)
    time.sleep(2)
    print("mode:", deploy.mode())


if __name__ == "__main__":
    main()
