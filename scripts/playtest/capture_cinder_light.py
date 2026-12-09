"""Re-shoot the Cinder shelf with a temporary test light so the geometry is visible."""

from __future__ import annotations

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

studios = bridge.studios_from_result(bridge.call(URL, TOKEN, TIMEOUT, "list_roblox_studios"))
rows = [row for row in studios if bridge.studio_id_of(row)]
STUDIO = bridge.studio_id_of(rows[0])


def luau(code: str, kind: str) -> str:
    result = bridge.call(
        URL, TOKEN, TIMEOUT, "execute_luau", code=code, datamodel_type=kind, studio_id=STUDIO
    )
    return bridge.result_text(result)


teleport = """
local player = game.Players:GetPlayers()[1]
local char = player and player.Character
if not char then return "no character" end
char:PivotTo(CFrame.new(0, -32, -2))
task.spawn(function()
  for i = 1, 80 do
    local h = player.Character and player.Character:FindFirstChildOfClass("Humanoid")
    if h then h.Health = h.MaxHealth end
    task.wait(0.25)
  end
end)
return "teleported"
"""
print("teleport:", luau(teleport, "Server")[:120])
time.sleep(2.0)

light = """
local old = workspace:FindFirstChild("CinderCaptureLight")
if old then old:Destroy() end
local part = Instance.new("Part")
part.Name = "CinderCaptureLight"
part.Anchored = true
part.CanCollide = false
part.CanQuery = false
part.Transparency = 1
part.Size = Vector3.new(0.2, 0.2, 0.2)
part.Position = Vector3.new(0, -28, 8)
part.Parent = workspace
local light = Instance.new("PointLight")
light.Range = 70
light.Brightness = 3
light.Color = Color3.fromRGB(255, 190, 120)
light.Shadows = false
light.Parent = part
local c = workspace.CurrentCamera
c.CameraType = Enum.CameraType.Scriptable
c.CFrame = CFrame.lookAt(Vector3.new(0, -22, 26), Vector3.new(0, -38, -2))
return "lit"
"""
print("light:", luau(light, "Client")[:120])
time.sleep(0.8)
result = bridge.call(
    URL, TOKEN, TIMEOUT, "screen_capture", capture_id="CinderLight", studio_id=STUDIO
)
files = [str(p) for p in bridge.save_images(result, OUT, "cinder-light")]
for path in files:
    print(path)
