"""Finish the second pass: pickaxe swing clip and the creature scan prompt still."""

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


def camera(eye: tuple[float, float, float], target: tuple[float, float, float]) -> str:
    return luau(
        "local c = workspace.CurrentCamera\n"
        "c.CameraType = Enum.CameraType.Scriptable\n"
        f"c.CFrame = CFrame.lookAt(Vector3.new({eye[0]}, {eye[1]}, {eye[2]}), "
        f"Vector3.new({target[0]}, {target[1]}, {target[2]}))\n"
        "return 'camera'\n",
        "Client",
    )


# 1. Pickaxe swing from a wide camera, activated through the tool.
print("pickaxe teleport:", luau(
    "local player = game.Players:GetPlayers()[1]\n"
    "local char = player and player.Character\n"
    "if not char then return 'no character' end\n"
    "char:PivotTo(CFrame.new(0, 4, 40))\n"
    "return 'teleported'\n",
    "Server",
)[:80])
time.sleep(1.2)
print("pickaxe camera:", camera((0, 18, 70), (0, 4, 40))[:80])
time.sleep(0.6)
bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=True, datamodel_type="Client", studio_id=STUDIO)
print("pickaxe activate:", luau(
    "local player = game.Players.LocalPlayer\n"
    "local char = player.Character\n"
    "local tool = char and char:FindFirstChildOfClass('Tool')\n"
    "if not tool then\n"
    "  local backpack = player:FindFirstChild('Backpack')\n"
    "  tool = backpack and backpack:FindFirstChildOfClass('Tool')\n"
    "end\n"
    "if tool then tool:Activate() return 'activated ' .. tool.Name end\n"
    "return 'no tool'\n",
    "Client",
)[:80])
time.sleep(3.0)
result = bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=False, datamodel_type="Client", studio_id=STUDIO)
print([str(p) for p in bridge.save_media(result, OUT, "pickaxe-wide")])

# 2. Creature scan prompt.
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
