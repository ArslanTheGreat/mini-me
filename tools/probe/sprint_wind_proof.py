#!/usr/bin/env python3
"""THE SPRINT BURST WIND PROOF, pass 330: all-around rings and parallel travel.

One fresh Play. Real Shift+W starts the sprint burst. The logger records burst speed and wind life.
During a burst Studio takes two frames while the particles are live: one from the eye-height chase
camera and one from the side camera. Each frame is captured right after a real Shift rising edge
starts a fresh burst (the capture lands about 0.1-0.4 s into the 0.42-0.58 s streak life). The count
reads the 3 rings, 4 points per ring, 12 attachments, 12 emitters, 32 streaks per burst, and checks
every emitter points straight back along movement with zero spread. No publish; save_place is only
called by the safe save step.
"""

from __future__ import annotations

import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))
sys.path.insert(0, str(ROOT / "tools" / "probe"))

import land_proof as lp  # noqa: E402
from playtest.mcp_http_bridge import save_images, image_bytes  # noqa: E402

OUT = ROOT / "projects" / "hidden-gems-beta" / "captures" / "wind330"
OUT.mkdir(parents=True, exist_ok=True)
X, Z = 4050, 880


def shot(name: str) -> list[str]:
    result = lp.call_tool("screen_capture", 180, capture_id="WIND330_" + name)
    return [str(p) for p in save_images(result, OUT, name)] if image_bytes(result) else []


CAMERA = r'''
local p = game:GetService("Players").LocalPlayer
local c = p.Character
local root = c and c:FindFirstChild("HumanoidRootPart")
local rs = game:GetService("RunService")
if _G.HG_FeelCam then pcall(function() rs:UnbindFromRenderStep("HG_FeelCam") end) end
if _G.HG_FixCam then pcall(function() rs:UnbindFromRenderStep("HG_FixCam") end) end
_G.HG_CAMYAW = 0
_G.HG_CAMTURN = 0
_G.HG_CAMMODE = _G.HG_CAMMODE or "chase"
rs:BindToRenderStep("HG_FeelCam", Enum.RenderPriority.Camera.Value + 10, function()
	local cam = workspace.CurrentCamera
	if not (cam and root and root.Parent) then return end
	local yaw = _G.HG_CAMYAW or 0
	local f = Vector3.new(-math.sin(math.rad(yaw)), 0, -math.cos(math.rad(yaw)))
	local r = Vector3.new(math.cos(math.rad(yaw)), 0, -math.sin(math.rad(yaw)))
	cam.CameraType = Enum.CameraType.Scriptable
	cam.FieldOfView = 60
	if _G.HG_CAMMODE == "side" then
		-- Side view: beside the body, looking across it, so the streaks read as parallel lines going back.
		local pos = root.Position - f * 1.5 + r * 8.5 + Vector3.new(0, 1.9, 0)
		cam.CFrame = CFrame.lookAt(pos, root.Position + Vector3.new(0, 1.1, 0))
	else
		-- Eye-height chase: behind and to the right.
		local pos = root.Position - f * 9 + r * 5.5 + Vector3.new(0, 2.6, 0)
		cam.CFrame = CFrame.lookAt(pos, root.Position + Vector3.new(0, 1.2, 0) + f * 1.5)
	end
end)
task.wait(0.3)
return "camera on: " .. tostring(_G.HG_CAMMODE)
'''

SET_CAMERA = r'''
_G.HG_CAMMODE = "%MODE%"
task.wait(0.25)
return "camera mode " .. tostring(_G.HG_CAMMODE)
'''

LOG_START = r'''
local p = game:GetService("Players").LocalPlayer
local rs = game:GetService("RunService")
if _G.HG_WLogConn then pcall(function() _G.HG_WLogConn:Disconnect() end) end
_G.HG_WLog = {}
local t0 = os.clock()
local lastB, lastAct, lastSpeed = 0, false, 0
local function add(text)
	table.insert(_G.HG_WLog, string.format("%.3f %s", os.clock() - t0, text))
end
_G.HG_WLogConn = rs.Heartbeat:Connect(function()
	if os.clock() - t0 > 5 then return end
	local c = p.Character
	local b = tonumber(p:GetAttribute("HG_SprintBurst")) or 0
	local act = p:GetAttribute("HG_SprintWindActive") == true
	local speed = tonumber(p:GetAttribute("HG_MoveWalkSpeed")) or 0
	local sprint = p:GetAttribute("HG_Sprint") == true
	if b > 0 and lastB <= 0 then
		add(string.format("BURST START sprint=%s burst=%.2f speed=%.1f wind=%s lastBurst=%s",
			tostring(sprint), b, speed, tostring(act), tostring(p:GetAttribute("HG_SprintWindLastBurst"))))
	end
	if b <= 0 and lastB > 0 then
		add(string.format("BURST END burst=%.2f speed=%.1f", b, speed))
	end
	if act and not lastAct then
		add(string.format("WIND START burst=%.2f speed=%.1f", b, speed))
	end
	if not act and lastAct then
		add(string.format("WIND END lastLife=%s burst=%.2f speed=%.1f", tostring(p:GetAttribute("HG_SprintWindLastLife")), b, speed))
	end
	if math.abs(speed - lastSpeed) > 0.01 and speed > 19 then
		add(string.format("speed=%.2f sprint=%s burst=%.2f wind=%s", speed, tostring(sprint), b, tostring(act)))
	end
	lastB, lastAct, lastSpeed = b, act, speed
end)
return "wind logger on"
'''

LOG_READ = r'''
local log = _G.HG_WLog or {}
return string.format("log rows %d:\n%s", #log, table.concat(log, "\n"))
'''

STATE = r'''
local p = game:GetService("Players").LocalPlayer
local c = p.Character
local parts, attachments, emitters, sounds, gui = 0, 0, 0, 0, 0
if c then
	for _, d in ipairs(c:GetDescendants()) do
		if d:IsA("BasePart") and d.Name == "HG_SprintWind" then parts += 1 end
		if d:IsA("Attachment") and d.Parent and d.Parent.Name == "HG_SprintWind" then attachments += 1 end
		if d:IsA("ParticleEmitter") then emitters += 1 end
		if d:IsA("Sound") and d.Parent and d.Parent.Name == "HG_SprintWind" then sounds += 1 end
		if d:IsA("GuiObject") or d:IsA("LayerCollector") then gui += 1 end
	end
end
local host = c and c:FindFirstChild("HG_SprintWind")
return string.format("wind active=%s starts=%s particles=%s lastBurst=%s burstParticles=%s soundPlays=%s lastLife=%s | host parts=%d attachments=%d emitters=%d sounds=%d gui=%d rings=%s pointsPerRing=%s | speed=%s sprint=%s burst=%s",
	tostring(p:GetAttribute("HG_SprintWindActive")), tostring(p:GetAttribute("HG_SprintWindStarts")),
	tostring(p:GetAttribute("HG_SprintWindParticles")), tostring(p:GetAttribute("HG_SprintWindLastBurst")),
	tostring(p:GetAttribute("HG_SprintWindBurstParticles")),
	tostring(p:GetAttribute("HG_SprintWindSoundPlays")), tostring(p:GetAttribute("HG_SprintWindLastLife")),
	parts, attachments, emitters, sounds, gui,
	tostring(host and host:GetAttribute("Rings")), tostring(host and host:GetAttribute("PointsPerRing")),
	tostring(p:GetAttribute("HG_MoveWalkSpeed")), tostring(p:GetAttribute("HG_Sprint")),
	tostring(p:GetAttribute("HG_SprintBurst")))
'''

COUNT_DURING = r'''
local p = game:GetService("Players").LocalPlayer
local c = p.Character
local parts, attachments, emitters, sounds, gui, activeE, countSum = 0, 0, 0, 0, 0, 0, 0
if c then
	for _, d in ipairs(c:GetDescendants()) do
		if d:IsA("BasePart") and d.Name == "HG_SprintWind" then parts += 1 end
		if d:IsA("Attachment") and d.Parent and d.Parent.Name == "HG_SprintWind" then attachments += 1 end
		if d:IsA("ParticleEmitter") then
			emitters += 1
			if d.Enabled then activeE += 1 end
			countSum += tonumber(d:GetAttribute("Count")) or 0
		end
		if d:IsA("Sound") and d.Parent and d.Parent.Name == "HG_SprintWind" then sounds += 1 end
		if d:IsA("GuiObject") or d:IsA("LayerCollector") then gui += 1 end
	end
end
local host = c and c:FindFirstChild("HG_SprintWind")
return string.format("DURING: active=%s windActiveAttr=%s burst=%s speed=%s | host part=%d attachments=%d emitters=%d enabledEmitters=%d sounds=%d gui=%d | countSum=%d rings=%s pointsPerRing=%s lastBurst=%s burstParticles=%s | anchored=%s transparency=%s",
	tostring(p:GetAttribute("HG_SprintWindActive")), tostring(host and host:GetAttribute("Active")),
	tostring(p:GetAttribute("HG_SprintBurst")), tostring(p:GetAttribute("HG_MoveWalkSpeed")),
	parts, attachments, emitters, activeE, sounds, gui, countSum,
	tostring(host and host:GetAttribute("Rings")), tostring(host and host:GetAttribute("PointsPerRing")),
	tostring(p:GetAttribute("HG_SprintWindLastBurst")), tostring(p:GetAttribute("HG_SprintWindBurstParticles")),
	tostring(host and host.Anchored), tostring(host and host.Transparency))
'''

WIND_CHECK = r'''
local p = game:GetService("Players").LocalPlayer
local c = p.Character
local root = c and c:FindFirstChild("HumanoidRootPart")
local host = c and c:FindFirstChild("HG_SprintWind")
if not (root and host) then return "WIND_CHECK: no host" end
local attachments, emitters, enabled, countSum = 0, 0, 0, 0
local rows, backs = {}, {}
for _, d in ipairs(host:GetDescendants()) do
	if d:IsA("Attachment") then attachments += 1 end
	if d:IsA("ParticleEmitter") then
		emitters += 1
		if d.Enabled then enabled += 1 end
		local n = tonumber(d:GetAttribute("Count")) or 0
		countSum += n
		table.insert(rows, string.format("%s/%s:%d", tostring(d:GetAttribute("Ring")), tostring(d:GetAttribute("Point")), n))
		local a = d.Parent
		if a and a:IsA("Attachment") then
			local back = a.CFrame:VectorToWorldSpace(Vector3.new(0, 0, 1))
			table.insert(backs, string.format("%.3f,%.3f,%.3f", back.X, back.Y, back.Z))
		end
	end
end
local look = host.CFrame.LookVector
local vel = root.AssemblyLinearVelocity
local flat = Vector3.new(vel.X, 0, vel.Z)
local dir = if flat.Magnitude > 0.5 then flat.Unit else look
local travel = -dir
local firstBack = backs[1] or "none"
local sameBack = true
for _, b in ipairs(backs) do
	if b ~= firstBack then sameBack = false end
end
local backVec = if #backs > 0 then host.CFrame:VectorToWorldSpace(Vector3.new(0, 0, 1)) else Vector3.zero
local dotTravel = backVec:Dot(travel)
return string.format("WIND_CHECK: rings=%s pointsPerRing=%s attachments=%d emitters=%d enabled=%d countSum=%d | lastBurst=%s burstParticles=%s starts=%s | hostLook=(%.2f,%.2f,%.2f) moveDir=(%.2f,%.2f,%.2f) allBacksSame=%s backDotTravel=%.3f | rows=%s",
	tostring(host:GetAttribute("Rings")), tostring(host:GetAttribute("PointsPerRing")),
	attachments, emitters, enabled, countSum,
	tostring(p:GetAttribute("HG_SprintWindLastBurst")), tostring(p:GetAttribute("HG_SprintWindBurstParticles")),
	tostring(p:GetAttribute("HG_SprintWindStarts")), look.X, look.Y, look.Z, dir.X, dir.Y, dir.Z,
	tostring(sameBack), dotTravel, table.concat(rows, ", "))
'''

def stand_reset() -> None:
    lp.clear_keys()
    print("stand:", lp.client(lp.STAND.replace("%X%", str(X)).replace("%Z%", str(Z))))
    time.sleep(0.8)


def burst_frame(name: str, mode: str) -> list[str]:
    print(f"\n=== {name.upper()} FRAME ({mode}) ===")
    stand_reset()
    print("camera:", lp.client(SET_CAMERA.replace("%MODE%", mode)))
    print("reset:", lp.client(STATE))
    # Settle into a real sprint first: W held, then a first Shift press.
    print("keys W:", lp.keys([{"action": "keyDown", "key_code": "W"}]))
    time.sleep(0.45)
    print("keys sprint:", lp.keys([{"action": "keyDown", "key_code": "LeftShift"}]))
    time.sleep(0.45)
    # Release Shift so the next Shift press is a real rising edge that starts a fresh 0.25 s burst.
    print("keys release:", lp.keys([{"action": "keyUp", "key_code": "LeftShift"}]))
    time.sleep(0.12)
    print("before burst:", lp.client(STATE))
    t0 = time.time()
    print("keys burst:", lp.keys([{"action": "keyDown", "key_code": "LeftShift"}]))
    t_press = time.time()
    files = shot(name)
    t_shot = time.time()
    print("burst->capture_start=%.3fs capture_call=%.3fs shot %s: %s"
          % (t_press - t0, t_shot - t_press, name, files))
    print("during:", lp.client(COUNT_DURING))
    print("check:", lp.client(WIND_CHECK))
    lp.keys([{"action": "keyUp", "key_code": "W"}, {"action": "keyUp", "key_code": "LeftShift"}])
    time.sleep(0.8)
    print("after:", lp.client(STATE))
    return files


def main() -> int:
    state = lp.txt("get_studio_state", 40)
    if "Mode: Play" not in state:
        print("start play:", lp.txt("start_stop_play", 180, is_start=True))
        for _ in range(40):
            time.sleep(2)
            s = lp.client('local c = game:GetService("Players").LocalPlayer.Character '
                          'local h = c and c:FindFirstChildOfClass("Humanoid") '
                          'return h and tostring(h:GetState()) or "NONE"')
            if "Running" in s:
                break
    time.sleep(2)
    print("build:", lp.server(lp.BUILD))
    print("hide:", lp.client(lp.HIDE))
    print(lp.client(lp.STAND.replace("%X%", str(X)).replace("%Z%", str(Z))))
    time.sleep(1.0)
    print("camera:", lp.client(CAMERA))
    lp.clear_keys()
    time.sleep(0.3)
    print("setup:", lp.client(STATE))
    print(lp.client(LOG_START))

    # 1. Real burst at full speed, no pause: measures the burst speed and the wind life.
    print("\n=== REAL BURST (timing)")
    lp.keys([
        {"action": "keyDown", "key_code": "LeftShift"},
        {"action": "keyDown", "key_code": "W"},
    ])
    time.sleep(0.55)
    lp.keys([{"action": "keyUp", "key_code": "W"}, {"action": "keyUp", "key_code": "LeftShift"}])
    time.sleep(0.4)
    print("after real burst:", lp.client(STATE))
    print(lp.client(LOG_READ))

    # 2. Two frozen frames during real bursts: chase camera and side camera, with the count.
    chase = burst_frame("chase", "chase")
    side = burst_frame("side", "side")
    print("\nFRAMES chase=" + str(chase) + " side=" + str(side))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
