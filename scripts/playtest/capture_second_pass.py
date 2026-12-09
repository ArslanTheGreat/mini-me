"""Second-pass captures: zoomed-out world, vehicle, pickaxe and a creature scan prompt."""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mcp_http_bridge as bridge  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "captures" / "second-pass"
URL = os.environ["ROBLOX_MCP_BRIDGE_URL"]
TOKEN = os.environ["ROBLOX_MCP_BRIDGE_TOKEN"]
TIMEOUT = 120.0

studios = bridge.studios_from_result(bridge.call(URL, TOKEN, TIMEOUT, "list_roblox_studios"))
rows = [row for row in studios if bridge.studio_id_of(row)]
STUDIO = bridge.studio_id_of(rows[0])
OUT.mkdir(parents=True, exist_ok=True)


def luau(code: str, kind: str) -> str:
    result = bridge.call(
        URL, TOKEN, TIMEOUT, "execute_luau", code=code, datamodel_type=kind, studio_id=STUDIO
    )
    return bridge.result_text(result)


def shot(stem: str) -> list[str]:
    result = bridge.call(
        URL, TOKEN, TIMEOUT, "screen_capture", capture_id=f"Pass2_{stem}", studio_id=STUDIO
    )
    return [str(p) for p in bridge.save_images(result, OUT, stem)]


def clip(stem: str, seconds: float) -> list[str]:
    bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=True, datamodel_type="Client", studio_id=STUDIO)
    time.sleep(seconds)
    result = bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=False, datamodel_type="Client", studio_id=STUDIO)
    return [str(p) for p in bridge.save_media(result, OUT, stem)]


def teleport(x: float, y: float, z: float) -> str:
    return luau(
        "local player = game.Players:GetPlayers()[1]\n"
        "local char = player and player.Character\n"
        "if not char then return 'no character' end\n"
        f"char:PivotTo(CFrame.new({x}, {y}, {z}))\n"
        "return 'teleported'\n",
        "Server",
    )


def camera(eye: tuple[float, float, float], target: tuple[float, float, float]) -> str:
    return luau(
        "local c = workspace.CurrentCamera\n"
        "c.CameraType = Enum.CameraType.Scriptable\n"
        f"c.CFrame = CFrame.lookAt(Vector3.new({eye[0]}, {eye[1]}, {eye[2]}), "
        f"Vector3.new({target[0]}, {target[1]}, {target[2]}))\n"
        "return 'camera'\n",
        "Client",
    )


# Keep the player alive through the tour.
luau(
    "local player = game.Players:GetPlayers()[1]\n"
    "task.spawn(function()\n"
    "  for i = 1, 240 do\n"
    "    local h = player.Character and player.Character:FindFirstChildOfClass('Humanoid')\n"
    "    if h then h.Health = h.MaxHealth end\n"
    "    task.wait(0.25)\n"
    "  end\n"
    "end)\n"
    "return 'healing'\n",
    "Server",
)

# 1. Zoomed-out surface, reef and volcano.
STOPS = [
    ("surface-zoomout", (0, 4, 40), (0, 100, 190), (0, 4, 40)),
    ("reef-zoomout", (0, -26, 620), (0, 40, 760), (0, -30, 620)),
    ("volcano-zoomout", (1650, 184, -1500), (1650, 300, -1250), (1650, 160, -1500)),
]
for name, at, eye, target in STOPS:
    print(name, teleport(*at)[:80])
    time.sleep(1.6)
    print(name, camera(eye, target)[:80])
    time.sleep(0.7)
    print(shot(name))

# 2. Vehicle at the harbor.
print("vehicle teleport:", teleport(0, 4, 268)[:80])
time.sleep(1.6)
print("vehicle fire:", luau(
    "local remote = game:GetService('ReplicatedStorage'):FindFirstChild('HiddenGemsAction')\n"
    "if remote then remote:FireServer('QuickVehicle') end\n"
    "return 'fired'\n",
    "Client",
)[:80])
time.sleep(2.0)
print("vehicle camera:", camera((0, 26, 300), (0, 4, 268))[:80])
time.sleep(0.7)
print(shot("vehicle"))

# 3. Pickaxe swing from a wider camera.
print("pickaxe teleport:", teleport(0, 4, 40)[:80])
time.sleep(1.2)
print("pickaxe camera:", camera((0, 18, 70), (0, 4, 40))[:80])
time.sleep(0.6)
bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=True, datamodel_type="Client", studio_id=STUDIO)
bridge.call(
    URL, TOKEN, TIMEOUT, "user_mouse_input",
    actions=[{"action": "move", "x": 1272, "y": 576}, {"action": "click", "button": "Left"}],
    datamodel_type="Client", studio_id=STUDIO,
)
time.sleep(3.0)
result = bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=False, datamodel_type="Client", studio_id=STUDIO)
print([str(p) for p in bridge.save_media(result, OUT, "pickaxe-wide")])

# 4. Creature scan prompt: add the prompt to the first creature and stand near it.
scan = """
local wildlife = workspace:FindFirstChild("Wildlife")
local creature = wildlife and wildlife:GetChildren()[1]
if not creature then return "no creature" end
local body = creature.PrimaryPart or creature:FindFirstChild("Body")
if not body then return "no body" end
local prompt = body:FindFirstChild("ScanPrompt")
if not prompt then
  prompt = Instance.new("ProximityPrompt")
  prompt.Name = "ScanPrompt"
  prompt.ActionText = "Scan"
  prompt.ObjectText = creature.Name
  prompt.HoldDuration = 0.35
  prompt.MaxActivationDistance = 10
  prompt.RequiresLineOfSight = false
  prompt.Parent = body
end
local player = game.Players:GetPlayers()[1]
local char = player and player.Character
if char then char:PivotTo(body.CFrame * CFrame.new(0, 3, 6)) end
return string.format("%s|%.1f|%.1f|%.1f", creature.Name, body.Position.X, body.Position.Y, body.Position.Z)
"""
scan_result = luau(scan, "Server")
print("scan:", scan_result[:120])
time.sleep(1.4)
parts = scan_result.split("|")
if len(parts) == 4:
    x, y, z = (float(value) for value in parts[1:])
    print("scan camera:", camera((x, y + 6, z + 12), (x, y, z))[:80])
else:
    print("scan camera: skipped, no position")
time.sleep(0.7)
print(shot("creature-scan"))
