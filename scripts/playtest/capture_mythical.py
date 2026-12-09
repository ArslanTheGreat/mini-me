"""Probe the new mythical sighting in the live tab and capture one still."""

from __future__ import annotations

import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mcp_http_bridge as bridge  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "captures" / "mythical"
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
        URL, TOKEN, TIMEOUT, "screen_capture", capture_id=f"Myth_{stem}", studio_id=STUDIO
    )
    return [str(p) for p in bridge.save_images(result, OUT, stem)]


source = (ROOT / "projects" / "hidden-gems" / "src" / "server" / "MythicalSightings.luau").read_text()
probe = (
    "local source = [====[\n" + source + "\n]====]\n"
    "local module = game.ServerScriptService:FindFirstChild('MythicalSightingsProbe')\n"
    "if module then module:Destroy() end\n"
    "module = Instance.new('ModuleScript')\n"
    "module.Name = 'MythicalSightingsProbe'\n"
    "module.Source = source\n"
    "module.Parent = game.ServerScriptService\n"
    "local ok, result = pcall(function() return require(module) end)\n"
    "if not ok then return 'require failed: ' .. tostring(result) end\n"
    "local ok2, err = pcall(function() result.start({ notify = function(player, message) print('[probe]', message) end }) end)\n"
    "if not ok2 then return 'start failed: ' .. tostring(err) end\n"
    "task.wait(1.5)\n"
    "local player = game.Players:GetPlayers()[1]\n"
    "local modelName = player and player:GetAttribute('MythicalModel')\n"
    "local model = modelName and workspace:FindFirstChild(modelName, true)\n"
    "local root = model and (model.PrimaryPart or model:FindFirstChildWhichIsA('BasePart'))\n"
    "if not root then return 'no model' end\n"
    "return string.format('%.1f,%.1f,%.1f', root.Position.X, root.Position.Y, root.Position.Z)\n"
)
print("probe:", luau(probe, "Server")[:200])
time.sleep(1.0)

position = luau(
    "local player = game.Players:GetPlayers()[1]\n"
    "local modelName = player and player:GetAttribute('MythicalModel')\n"
    "local model = modelName and workspace:FindFirstChild(modelName, true)\n"
    "local root = model and (model.PrimaryPart or model:FindFirstChildWhichIsA('BasePart'))\n"
    "if not root then return '0,0,0' end\n"
    "return string.format('%.1f,%.1f,%.1f', root.Position.X, root.Position.Y, root.Position.Z)\n",
    "Server",
)
print("position:", position[:80])
try:
    x, y, z = [float(part) for part in position.strip().split(",")]
except ValueError:
    x, y, z = -132.0, 4.0, 330.0

print("teleport:", luau(
    "local player = game.Players:GetPlayers()[1]\n"
    "local char = player and player.Character\n"
    "if not char then return 'no character' end\n"
    f"char:PivotTo(CFrame.new({x + 0.0}, {y + 4.0}, {z + 12.0}))\n"
    "return 'teleported'\n",
    "Server",
)[:80])
time.sleep(1.4)
print("camera:", luau(
    "local c = workspace.CurrentCamera\n"
    "c.CameraType = Enum.CameraType.Scriptable\n"
    f"c.CFrame = CFrame.lookAt(Vector3.new({x + 0.0}, {y + 6.0}, {z + 16.0}), "
    f"Vector3.new({x + 0.0}, {y + 2.0}, {z + 0.0}))\n"
    "return 'camera'\n",
    "Client",
)[:80])
time.sleep(0.8)
print("shot:", shot("mythical-sighting-1"))
