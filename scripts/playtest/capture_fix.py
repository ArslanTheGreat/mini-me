"""Inspect the server girl's nameplate, frame her face, and re-shoot the weak stops."""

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
        URL, TOKEN, TIMEOUT, "screen_capture", capture_id=f"Fix_{stem}", studio_id=STUDIO
    )
    return [str(p) for p in bridge.save_images(result, OUT, stem)]


def clip(stem: str, seconds: float) -> list[str]:
    bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=True, datamodel_type="Client", studio_id=STUDIO)
    time.sleep(seconds)
    result = bridge.call(URL, TOKEN, TIMEOUT, "video_capture", is_start=False, datamodel_type="Client", studio_id=STUDIO)
    return [str(p) for p in bridge.save_media(result, OUT, stem)]


OUT.mkdir(parents=True, exist_ok=True)
studios = bridge.studios_from_result(bridge.call(URL, TOKEN, TIMEOUT, "list_roblox_studios"))
rows = [row for row in studios if bridge.studio_id_of(row)]
STUDIO = bridge.studio_id_of(rows[0])
report: dict[str, object] = {"files": [], "inspect": None}

inspect = """
local model = workspace:FindFirstChild("GemMuseSummon", true)
if not model then return "no model" end
local lines = { "model=" .. model:GetFullName() }
for _, d in model:GetDescendants() do
  if d:IsA("BillboardGui") then
    table.insert(lines, string.format("gui=%s enabled=%s size=%s offset=%s max=%s parent=%s",
      d:GetFullName(), tostring(d.Enabled), tostring(d.Size), tostring(d.StudsOffset), tostring(d.MaxDistance), d.Parent.Name))
    for _, t in d:GetDescendants() do
      if t:IsA("TextLabel") then
        table.insert(lines, string.format("label=%s text=%q size=%s visible=%s", t.Name, t.Text, tostring(t.TextSize), tostring(t.Visible)))
      end
    end
  end
end
return table.concat(lines, " | ")
"""
report["inspect"] = luau(inspect, "Server")
print("inspect:", report["inspect"][:900])

# Frame the girl's face: camera on her front-left, player off to the right.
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
return "face framed"
"""
print("face:", luau(face, "Client")[:200])
time.sleep(0.8)
report["files"] += shot("summon-face")

# Re-shoot the weak stops with player-relative cameras.
STOPS = [
    ("reef", (0, -30, 620), 14, 42),
    ("volcano", (1650, 180, -1500), 22, 55),
    ("cinder", (0, -40, -2), 9, 30),
]
for name, center, up, back in STOPS:
    teleport = (
        "local player = game.Players:GetPlayers()[1]\n"
        "local char = player and player.Character\n"
        "if not char then return 'no character' end\n"
        f"char:PivotTo(CFrame.new({center[0]}, {center[1] + 4}, {center[2]}))\n"
        "return 'teleported'\n"
    )
    print(name, "teleport:", luau(teleport, "Server")[:100])
    time.sleep(1.4)
    cam = (
        "local player = game.Players.LocalPlayer\n"
        "local char = player.Character\n"
        "local root = char and char:FindFirstChild('HumanoidRootPart')\n"
        "if not root then return 'no root' end\n"
        "local p = root.Position\n"
        f"local eye = p + Vector3.new(0, {up}, {back})\n"
        "local c = workspace.CurrentCamera\n"
        "c.CameraType = Enum.CameraType.Scriptable\n"
        "c.CFrame = CFrame.lookAt(eye, p + Vector3.new(0, 2, 0))\n"
        "return 'wide'\n"
    )
    print(name, "wide:", luau(cam, "Client")[:100])
    time.sleep(0.7)
    report["files"] += shot(f"{name}-wide2")
    close = (
        "local player = game.Players.LocalPlayer\n"
        "local char = player.Character\n"
        "local root = char and char:FindFirstChild('HumanoidRootPart')\n"
        "if not root then return 'no root' end\n"
        "local p = root.Position\n"
        "local eye = p + Vector3.new(12, 5, 16)\n"
        "local c = workspace.CurrentCamera\n"
        "c.CameraType = Enum.CameraType.Scriptable\n"
        "c.CFrame = CFrame.lookAt(eye, p + Vector3.new(0, 2, 0))\n"
        "return 'close'\n"
    )
    print(name, "close:", luau(close, "Client")[:100])
    time.sleep(0.7)
    report["files"] += shot(f"{name}-close2")

(OUT / "fix-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
for path in report["files"]:
    print(path)
