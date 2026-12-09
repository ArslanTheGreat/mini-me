"""Capture the server-owned Muse summon and a four-stop world tour.

Injects the new server module and a no-op local companion into the open Studio place,
starts a playtest, summons Mica on the server, then visits the surface, reef, volcano
and Cinder shelf for wide stills, close stills and short clips.
"""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mcp_http_bridge as bridge  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "captures" / "world-tour"
URL = os.environ["ROBLOX_MCP_BRIDGE_URL"]
TOKEN = os.environ["ROBLOX_MCP_BRIDGE_TOKEN"]
TIMEOUT = 120.0

NOOP = """--!strict
local MuseCompanion = {}
function MuseCompanion.start(): () end
function MuseCompanion.stop(): () end
return MuseCompanion
"""


def luau(code: str, kind: str) -> str:
    result = bridge.call(
        URL, TOKEN, TIMEOUT, "execute_luau", code=code, datamodel_type=kind, studio_id=STUDIO
    )
    return bridge.result_text(result)


def shot(stem: str) -> list[str]:
    result = bridge.call(
        URL, TOKEN, TIMEOUT, "screen_capture", capture_id=f"Tour_{stem}", studio_id=STUDIO
    )
    return [str(p) for p in bridge.save_images(result, OUT, stem)]


def clip(stem: str, seconds: float) -> list[str]:
    args = {"datamodel_type": "Client", "studio_id": STUDIO}
    bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=True, **args)
    time.sleep(seconds)
    result = bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=False, **args)
    return [str(p) for p in bridge.save_media(result, OUT, stem)]


def camera(eye: tuple[float, float, float], target: tuple[float, float, float]) -> str:
    return (
        "local c = workspace.CurrentCamera\n"
        "c.CameraType = Enum.CameraType.Scriptable\n"
        f"c.CFrame = CFrame.lookAt(Vector3.new({eye[0]}, {eye[1]}, {eye[2]}), "
        f"Vector3.new({target[0]}, {target[1]}, {target[2]}))\n"
        "return 'camera set'\n"
    )


def orbit(center: tuple[float, float, float], radius: float, height: float) -> str:
    return (
        "task.spawn(function()\n"
        "  local c = workspace.CurrentCamera\n"
        "  c.CameraType = Enum.CameraType.Scriptable\n"
        f"  local center = Vector3.new({center[0]}, {center[1]}, {center[2]})\n"
        "  for i = 1, 110 do\n"
        "    local a = math.rad(i * 3.6)\n"
        f"    c.CFrame = CFrame.lookAt(center + Vector3.new(math.cos(a) * {radius}, {height}, math.sin(a) * {radius}), center)\n"
        "    task.wait(0.033)\n"
        "  end\n"
        "end)\n"
        "return 'orbit'\n"
    )


def teleport(center: tuple[float, float, float]) -> str:
    return (
        "local player = game.Players:GetPlayers()[1]\n"
        "local char = player and player.Character\n"
        "if not char then return 'no character' end\n"
        f"char:PivotTo(CFrame.new({center[0]}, {center[1] + 4}, {center[2]}))\n"
        "return 'teleported'\n"
    )


OUT.mkdir(parents=True, exist_ok=True)
studios = bridge.studios_from_result(
    bridge.call(URL, TOKEN, TIMEOUT, "list_roblox_studios")
)
rows = [row for row in studios if bridge.studio_id_of(row)]
if not rows:
    raise SystemExit("no Studio connected")
STUDIO = bridge.studio_id_of(rows[0])
report: dict[str, object] = {"studio_id": STUDIO, "files": [], "errors": []}

# 1. Inject the server module and silence the old local builder.
source = (ROOT / "projects/hidden-gems/src/server/MuseSummon.luau").read_text(encoding="utf-8")
inject = f"""
local server = game:GetService("ServerScriptService"):FindFirstChild("Server")
if not server then return "no Server folder" end
local module = server:FindFirstChild("MuseSummon")
if not module then
  module = Instance.new("ModuleScript")
  module.Name = "MuseSummon"
  module.Parent = server
end
module.Source = [==[
{source}
]==]
local client = game:GetService("StarterPlayer").StarterPlayerScripts:FindFirstChild("Client")
local companion = client and client:FindFirstChild("MuseCompanion")
if companion then
  companion.Source = [==[
{NOOP}
]==]
end
return "injected"
"""
print("inject:", luau(inject, "Edit")[:200])

# 2. Play and frame the spot where the server girl will stand.
bridge.call(URL, TOKEN, TIMEOUT, "start_stop_play", is_start=True, studio_id=STUDIO)
time.sleep(9)
frame = """
local player = game.Players.LocalPlayer
local char = player.Character
local root = char and char:FindFirstChild("HumanoidRootPart")
if not root then return "no root" end
local foot = char:FindFirstChild("LeftFoot") or char:FindFirstChild("Left Leg")
local groundY = if foot then foot.Position.Y - foot.Size.Y / 2 else root.Position.Y - 2.5
local target = root.CFrame * CFrame.new(2.15, 0, 1.75)
local girl = Vector3.new(target.X, groundY, target.Z)
local eye = girl + root.CFrame.RightVector * 4.0 + root.CFrame.LookVector * 2.0 + Vector3.new(0, 2.6, 0)
local c = workspace.CurrentCamera
c.CameraType = Enum.CameraType.Scriptable
c.CFrame = CFrame.lookAt(eye, girl + Vector3.new(0, 2.6, 0))
return "framed"
"""
print("frame:", luau(frame, "Client")[:200])

# 3. Record the summon, then a still.
bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=True, datamodel_type="Client", studio_id=STUDIO)
summon = """
local ServerScriptService = game:GetService("ServerScriptService")
local MuseSummon = require(ServerScriptService.Server:WaitForChild("MuseSummon"))
local player = game.Players:GetPlayers()[1]
MuseSummon.start({
  get_muse = function(p) return "mica", 3 end,
  notify = function(p, msg) print("[muse] " .. msg) end,
})
return tostring(MuseSummon.summon(player))
"""
print("summon:", luau(summon, "Server")[:200])
time.sleep(3.4)
result = bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=False, datamodel_type="Client", studio_id=STUDIO)
report["files"] += [str(p) for p in bridge.save_media(result, OUT, "summon-server")]
time.sleep(0.4)
report["files"] += shot("summon-server-still")

# 4. World tour: wide still, close still, orbit clip at each stop.
STOPS = [
    ("surface", (0, 0, 40), (0, 95, 175), (20, 9, 72)),
    ("reef", (0, -30, 620), (0, 70, 790), (26, -14, 662)),
    ("volcano", (1650, 180, -1500), (1650, 345, -1290), (1690, 208, -1418)),
    ("cinder", (0, -40, -2), (0, 55, 135), (24, -28, 32)),
]
for name, center, wide, close in STOPS:
    print(name, "teleport:", luau(teleport(center), "Server")[:120])
    time.sleep(1.6)
    print(name, "wide:", luau(camera(wide, center), "Client")[:120])
    time.sleep(0.6)
    report["files"] += shot(f"{name}-wide")
    print(name, "close:", luau(camera(close, center), "Client")[:120])
    time.sleep(0.6)
    report["files"] += shot(f"{name}-close")
    bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=True, datamodel_type="Client", studio_id=STUDIO)
    print(name, "orbit:", luau(orbit(center, 30, 12), "Client")[:120])
    time.sleep(3.6)
    result = bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=False, datamodel_type="Client", studio_id=STUDIO)
    report["files"] += [str(p) for p in bridge.save_media(result, OUT, f"{name}-orbit")]

console = bridge.result_text(
    bridge.call(URL, TOKEN, TIMEOUT, "get_console_output", studio_id=STUDIO)
)
report["console_tail"] = console[-3000:]
(OUT / "tour-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
for path in report["files"]:
    print(path)
print(f"done: {len(report['files'])} files")
