"""Live-check the client nameplate and re-shoot the volcano, Cinder and reef with healing."""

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


def luau(code: str, kind: str) -> str:
    result = bridge.call(
        URL, TOKEN, TIMEOUT, "execute_luau", code=code, datamodel_type=kind, studio_id=STUDIO
    )
    return bridge.result_text(result)


def shot(stem: str) -> list[str]:
    result = bridge.call(
        URL, TOKEN, TIMEOUT, "screen_capture", capture_id=f"Final_{stem}", studio_id=STUDIO
    )
    return [str(p) for p in bridge.save_images(result, OUT, stem)]


OUT.mkdir(parents=True, exist_ok=True)
studios = bridge.studios_from_result(bridge.call(URL, TOKEN, TIMEOUT, "list_roblox_studios"))
rows = [row for row in studios if bridge.studio_id_of(row)]
STUDIO = bridge.studio_id_of(rows[0])
report: dict[str, object] = {"files": []}

# 1. Put the client nameplate module into the running PlayerScripts and start it.
source = (ROOT / "projects/hidden-gems/src/client/MuseNameplates.luau").read_text(encoding="utf-8")
inject = f"""
local client = game.Players.LocalPlayer.PlayerScripts:FindFirstChild("Client")
if not client then return "no Client folder" end
local module = client:FindFirstChild("MuseNameplates")
if not module then
  module = Instance.new("ModuleScript")
  module.Name = "MuseNameplates"
  module.Parent = client
end
module.Source = [==[
{source}
]==]
return "injected"
"""
print("inject:", luau(inject, "Client")[:200])
start = """
local client = game.Players.LocalPlayer.PlayerScripts:WaitForChild("Client")
local module = require(client:WaitForChild("MuseNameplates"))
module.start()
local model = workspace:FindFirstChild("GemMuseSummon", true)
local head = model and model:FindFirstChild("Head")
local plates = 0
if head then
  for _, d in head:GetChildren() do
    if d:IsA("BillboardGui") and d.Name == "MuseNameplate" then plates += 1 end
  end
end
return "started; plates=" .. tostring(plates)
"""
print("start:", luau(start, "Client")[:200])

face = """
local player = game.Players.LocalPlayer
local char = player.Character
local root = char and char:FindFirstChild("HumanoidRootPart")
if not root then return "no root" end
local foot = char:FindFirstChild("LeftFoot") or char:FindFirstChild("Left Leg")
local groundY = if foot then foot.Position.Y - foot.Size.Y / 2 else root.Position.Y - 2.5
local target = root.CFrame * CFrame.new(2.15, 0, 1.75)
local girl = Vector3.new(target.X, groundY, target.Z)
local eye = girl - root.CFrame.RightVector * 4.2 - root.CFrame.LookVector * 0.3 + Vector3.new(0, 2.5, 0)
local c = workspace.CurrentCamera
c.CameraType = Enum.CameraType.Scriptable
c.CFrame = CFrame.lookAt(eye, girl + Vector3.new(0, 2.5, 0))
return "face"
"""
print("face:", luau(face, "Client")[:100])
time.sleep(0.8)
report["files"] += shot("summon-plate")

# 2. Keep the player alive through the tour, then re-shoot the three stops.
heal = """
local player = game.Players:GetPlayers()[1]
task.spawn(function()
  for i = 1, 240 do
    local char = player.Character
    local hum = char and char:FindFirstChildOfClass("Humanoid")
    if hum then hum.Health = hum.MaxHealth end
    task.wait(0.25)
  end
end)
return "healing"
"""
print("heal:", luau(heal, "Server")[:100])

STOPS = [
    ("volcano", (1650, 184, -1500), (1650, 300, -1120), (1650, 160, -1500)),
    ("cinder", (0, -36, -2), (0, -26, 22), (0, -38, -2)),
    ("reef", (0, -26, 620), (0, -12, 680), (0, -30, 620)),
]
for name, center, eye, target in STOPS:
    teleport = (
        "local player = game.Players:GetPlayers()[1]\n"
        "local char = player and player.Character\n"
        "if not char then return 'no character' end\n"
        f"char:PivotTo(CFrame.new({center[0]}, {center[1] + 4}, {center[2]}))\n"
        "return 'teleported'\n"
    )
    print(name, "teleport:", luau(teleport, "Server")[:100])
    time.sleep(2.0)
    cam = (
        "local c = workspace.CurrentCamera\n"
        "c.CameraType = Enum.CameraType.Scriptable\n"
        f"c.CFrame = CFrame.lookAt(Vector3.new({eye[0]}, {eye[1]}, {eye[2]}), "
        f"Vector3.new({target[0]}, {target[1]}, {target[2]}))\n"
        "return 'camera'\n"
    )
    print(name, "camera:", luau(cam, "Client")[:100])
    time.sleep(0.8)
    report["files"] += shot(f"{name}-wide3")

(OUT / "final-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
for path in report["files"]:
    print(path)
