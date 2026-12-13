#!/usr/bin/env python3
"""Pass 161 probe: what owns the pose and the tool after one swing, and did the blow land?

Stages the same seam the shots use, pushes the repo's swing and mining sources into Edit, plays, swings once and
reads the character back at three moments. Read-only proof, no save, the stage comes down at the end.
"""
from __future__ import annotations

import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

import juice_shots as j  # noqa: E402
import beta_push  # noqa: E402

FILES = [
    ("ReplicatedStorage.Shared.PickaxeClip", "projects/hidden-gems-beta/src/shared/PickaxeClip.luau"),
    ("ReplicatedStorage.Shared.PickaxeSwing", "projects/hidden-gems-beta/src/shared/PickaxeSwing.luau"),
    ("ReplicatedStorage.Shared.PickaxeIK", "projects/hidden-gems-beta/src/shared/PickaxeIK.luau"),
    ("ReplicatedStorage.Shared.PickaxeMotorChain", "projects/hidden-gems-beta/src/shared/PickaxeMotorChain.luau"),
    ("ServerScriptService.BetaServer.PhysicalMining", "projects/hidden-gems-beta/src/server/PhysicalMining.luau"),
    ("StarterPlayer.StarterPlayerScripts.BetaClient.MineLifeClient", "projects/hidden-gems-beta/src/client/MineLifeClient.luau"),
]

SNAP = '''local plr = game:GetService("Players").LocalPlayer
local ch = plr.Character
local hum = ch and ch:FindFirstChildOfClass("Humanoid")
local root = ch and ch:FindFirstChild("HumanoidRootPart")
local tool = ch and ch:FindFirstChildOfClass("Tool")
local hand = ch and (ch:FindFirstChild("RightHand") or ch:FindFirstChild("Right Arm"))
local h = tool and tool:FindFirstChild("Handle")
local ikc = hum and hum:FindFirstChild("HG_IKControl")
local animator = hum and hum:FindFirstChildOfClass("Animator")
local tracks = {}
if animator then
	for _, t in ipairs(animator:GetPlayingAnimationTracks()) do
		table.insert(tracks, string.format("%s@%.2f", t.Animation and t.Animation.Name or "?", t.TimePosition))
	end
end
local grips = {}
if hand then
	for _, d in ipairs(hand:GetChildren()) do
		if d:IsA("Motor6D") or d:IsA("Weld") then
			table.insert(grips, string.format("%s:%s->%s", d.Name, d.Part0 and d.Part0.Name or "-", d.Part1 and d.Part1.Name or "-"))
		end
	end
end
local rootPos = if root then string.format("%.2f,%.2f,%.2f", root.Position.X, root.Position.Y, root.Position.Z) else "-"
return table.concat({
	"state=" .. (hum and tostring(hum:GetState()) or "-"),
	"sit=" .. tostring(hum and hum.Sit),
	"flat=" .. tostring(hum and hum.PlatformStand),
	"root=" .. rootPos,
	"tool=" .. (tool and tool.Name or "none"),
	"bag=" .. tostring(ch and ch:FindFirstChildOfClass("Tool") == nil),
	"handToHandle=" .. ((h and hand) and string.format("%.2f", ((h :: BasePart).Position - (hand :: BasePart).Position).Magnitude) or "-"),
	"ik=" .. (ikc and "on" or "none"),
	"grips=" .. table.concat(grips, ","),
	"tracks=" .. table.concat(tracks, ","),
	"done=" .. tostring(ch and ch:GetAttribute("HG_SwingDone")),
	"src=" .. tostring(ch and ch:GetAttribute("HG_SwingSource")),
}, " | ")'''

SAMPLE = '''local plr = game:GetService("Players").LocalPlayer
local ch = plr.Character
local hum = ch and ch:FindFirstChildOfClass("Humanoid")
local root = ch and ch:FindFirstChild("HumanoidRootPart")
local tool = ch and ch:FindFirstChildOfClass("Tool")
if not root then return "no root" end
local v = (root :: BasePart).AssemblyLinearVelocity
return string.format("pos %.1f,%.1f,%.1f vel %.1f,%.1f,%.1f floor %s state %s tool %s ik %s",
	root.Position.X, root.Position.Y, root.Position.Z, v.X, v.Y, v.Z,
	tostring(hum and hum.FloorMaterial), tostring(hum and hum:GetState()), tostring(tool and tool.Name or "none"),
	tostring(hum and hum:FindFirstChild("HG_IKControl") ~= nil))'''

SERVER_SNAP = '''local seam = workspace:FindFirstChild("ShotSeam", true)
if not seam then return "no staged seam" end
local plr = game:GetService("Players"):GetPlayers()[1]
return string.format("hits=%s/%s stage=%s refused=%s", tostring(seam:GetAttribute("MineStr")), tostring(seam:GetAttribute("Hits")),
	tostring(seam:GetAttribute("StageName")), tostring(plr:GetAttribute("HG_LastRefusal")))'''


def main() -> int:
    bridge = j.Bridge()
    try:
        print("bridge up (" + bridge.probe() + ")", flush=True)
    except j.BridgeDown:
        print("bridge down")
        return 3

    stage = j.STAGE_EDIT
    stage = stage.replace("PAD_X", str(j.PAD[0])).replace("PAD_Y", str(j.PAD[1])).replace("PAD_Z", str(j.PAD[2]))
    stage = stage.replace("FACE_X", str(j.FACE[0])).replace("FACE_Y", str(j.FACE[1])).replace("FACE_Z", str(j.FACE[2]))
    stage = stage.replace("SUN_HOUR", str(j.SUN))
    placed = j.PLACE_PLAYER.replace("PLAYER_X", str(j.PLAYER[0])).replace("PLAYER_Y", str(j.PLAYER[1])).replace("PLAYER_Z", str(j.PLAYER[2]))
    placed = placed.replace("FACE_X", str(j.FACE[0])).replace("FACE_Y", str(j.FACE[1])).replace("FACE_Z", str(j.FACE[2]))

    try:
        j.wait_for_edit(bridge, print)
        print(bridge.edit(stage)[:60], flush=True)
        for place_path, repo_path in FILES:
            src = (ROOT / repo_path).read_text(encoding="utf-8")
            try:
                beta_push.push(place_path, src)
                print("pushed " + place_path.split(".")[-1], flush=True)
            except Exception as exc:  # noqa: BLE001
                print(f"push failed {place_path.split('.')[-1]}: {str(exc)[:80]}", flush=True)
        bridge.start_play()
        bridge.sleep(8)
        j.wait_for_play(bridge, print)
        j.reload_client(bridge)
        bridge.sleep(1.5)
        print(bridge.server(placed)[:70], flush=True)
        bridge.sleep(0.8)
        print("before  " + bridge.client(SNAP)[:220], flush=True)
        print("swing   " + bridge.client(j.SWING)[:30], flush=True)
        for step in range(1, 9):
            bridge.sleep(0.22)
            line = bridge.client(SAMPLE)
            print(f"t={step * 0.22:.2f}  " + line[:200], flush=True)
        print("server  " + bridge.server(SERVER_SNAP)[:160], flush=True)
        print("saves   " + bridge.server('local c = game:GetService("ServerStorage"):FindFirstChild("FallControl") if not c then return "no FallControl" end return "saves=" .. tostring(c:Invoke("Count"))')[:60], flush=True)
        console = str(bridge._beta.text("get_console_output", 60))
        for line in console.splitlines()[-500:]:
            if "[Mining]" in line or "[Swing]" in line:
                print("console " + line[:190], flush=True)
    finally:
        try:
            bridge.stop_play()
        except Exception as exc:  # noqa: BLE001
            print("stop failed: " + str(exc)[:60], flush=True)
        for _ in range(3):
            try:
                print(bridge.edit(j.TEARDOWN_EDIT)[:40], flush=True)
                break
            except Exception as exc:  # noqa: BLE001
                print("teardown retry: " + str(exc)[:50], flush=True)
                bridge.sleep(4)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
