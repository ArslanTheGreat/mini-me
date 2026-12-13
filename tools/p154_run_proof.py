#!/usr/bin/env python3
"""Pass 154: one Play session that proves the Ninja walk and run, and the foot drift.

W and W + LeftShift go in as real key input, because the player's own control module owns
`Humanoid:Move`. The client reports its position, its clip-loop count and the playing clip's phase
before and after each step, so the distance per loop is measured with no rounding by whole loops.

The drift is that distance per loop against the clip's own loop distance in `LocomotionSet.LOOP_STUDS`
(2.92 walk, 5.30 run).
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))

from playtest.mcp_http_bridge import call as raw_call, result_text  # noqa: E402

SID = os.environ.get("ROBLOX_MCP_STUDIO_ID") or "ad08a4a4-b86f-4ad8-9203-de108bdc0a36"
URL = os.environ["ROBLOX_MCP_BRIDGE_URL"]
TOKEN = os.environ["ROBLOX_MCP_BRIDGE_TOKEN"]
WALK_LOOP = 2.92
RUN_LOOP = 5.30

READ = """
local p = game:GetService("Players").LocalPlayer
local char = p.Character
local root = char and char:FindFirstChild("HumanoidRootPart")
if not root then return "no character" end
local hum = char:FindFirstChildOfClass("Humanoid")
local anim = hum and hum:FindFirstChildOfClass("Animator")
local state = tostring(p:GetAttribute("HG_MoveState"))
local phase = 0
local want = state == "walk" and "656121766" or (state == "run" and "656118852" or "")
for _, t in ipairs(anim and anim:GetPlayingAnimationTracks() or {}) do
	local id = tostring(t.Animation and t.Animation.AnimationId or "")
	if want ~= "" and id:find(want) and t.Length > 0 then
		phase = (t.TimePosition % t.Length) / t.Length
	end
end
return string.format("%.4f %.4f %.4f %d %.4f %s %.1f", root.Position.X, root.Position.Y, root.Position.Z,
	math.floor(tonumber(p:GetAttribute("HG_MoveCycles")) or 0), phase, state, hum and hum.WalkSpeed or -1)
"""

SPOT = """
local p = game:GetService("Players").LocalPlayer
local char = p.Character
local root = char:WaitForChild("HumanoidRootPart")
local spawn = workspace:FindFirstChildWhichIsA("SpawnLocation", true)
if spawn then
	local at = spawn.Position + Vector3.new(0, 3, 0)
	root.CFrame = CFrame.new(at, at + Vector3.new(0, 0, -12))
	task.wait(0.8)
end
p.Character:FindFirstChildOfClass("Humanoid").WalkSpeed = 18
return string.format("at %.1f,%.1f,%.1f", root.Position.X, root.Position.Y, root.Position.Z)
"""


def text(tool: str, timeout: float = 90.0, **arguments) -> str:
    arguments.setdefault("studio_id", SID)
    return result_text(raw_call(URL, TOKEN, timeout, tool, **arguments))


def luau(code: str, datamodel: str = "Client") -> str:
    return text("execute_luau", 90, code=code, datamodel_type=datamodel)


def keys(actions) -> None:
    text("user_keyboard_input", 60, actions=actions, datamodel_type="Client")


def read():
    answer = luau(READ).strip().split()
    if len(answer) != 7 or answer[0] == "no":
        raise RuntimeError("client read gave: " + " ".join(answer))
    return (float(answer[0]), float(answer[1]), float(answer[2]), int(answer[3]),
            float(answer[4]), answer[5], float(answer[6]))


def xz(a, b) -> float:
    return ((a[0] - b[0]) ** 2 + (a[2] - b[2]) ** 2) ** 0.5


def attempt() -> dict:
    text("start_stop_play", 180, is_start=True)
    start = None
    for _ in range(18):
        time.sleep(1.2)
        try:
            start = read()
            break
        except Exception:  # noqa: BLE001
            continue
    if start is None:
        raise RuntimeError("play never came up")
    print("up:", start)
    print("spot:", luau(SPOT))
    time.sleep(0.6)

    # walk
    a = read()
    keys([{"action": "keyDown", "key_code": "W"}])
    time.sleep(3.0)
    b = read()
    keys([{"action": "keyUp", "key_code": "W"}])
    print("walk end:", b)

    # sprint, and one picture while the run is live
    keys([{"action": "keyDown", "key_code": "W"}, {"action": "keyDown", "key_code": "LeftShift"}])
    time.sleep(1.0)
    shot = text("screen_capture", 120,
                camera_position=[b[0] + 7.0, b[1] + 2.0, b[2] + 7.0],
                look_at_position=[b[0], b[1] + 1.0, b[2]],
                capture_id="p154-run")
    time.sleep(1.2)
    c = read()
    keys([{"action": "keyUp", "key_code": "W"}, {"action": "keyUp", "key_code": "LeftShift"}])
    print("sprint end:", c)

    walk_loops = max(0.5, (b[3] + b[4]) - (a[3] + a[4]))
    run_loops = max(0.5, (c[3] + c[4]) - (b[3] + b[4]))
    walk_per = xz(a, b) / walk_loops
    run_per = xz(b, c) / run_loops
    return {
        "walk": {"studs": round(xz(a, b), 2), "loops": round(walk_loops, 2),
                 "per_loop": round(walk_per, 3), "clip": WALK_LOOP,
                 "drift_pct": round(abs(walk_per - WALK_LOOP) / WALK_LOOP * 100, 2),
                 "state": b[5], "walk_speed": b[6]},
        "run": {"studs": round(xz(b, c), 2), "loops": round(run_loops, 2),
                "per_loop": round(run_per, 3), "clip": RUN_LOOP,
                "drift_pct": round(abs(run_per - RUN_LOOP) / RUN_LOOP * 100, 2),
                "state": c[5], "walk_speed": c[6]},
        "shot": shot[:300],
    }


def main() -> int:
    last = ""
    for tries in range(1, 4):
        try:
            print(json.dumps(attempt(), indent=1))
            return 0
        except Exception as exc:  # noqa: BLE001
            last = str(exc)
            print("attempt %d failed: %s" % (tries, last))
            try:
                keys([{"action": "keyUp", "key_code": "W"}, {"action": "keyUp", "key_code": "LeftShift"}])
            except Exception:  # noqa: BLE001
                pass
            try:
                text("start_stop_play", 180, is_start=False)
            except Exception:  # noqa: BLE001
                pass
            time.sleep(3)
    print("no measurement: " + last)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
