"""Capture the opaque Hidden Gems splash: loading, ready, then PLAY."""

from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import mcp_http_bridge as bridge  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "captures" / "splash"
URL = os.environ["ROBLOX_MCP_BRIDGE_URL"]
TOKEN = os.environ["ROBLOX_MCP_BRIDGE_TOKEN"]
TIMEOUT = 120.0


def luau(code: str, kind: str = "Client") -> str:
    return bridge.text_of(URL, TOKEN, TIMEOUT, code, STUDIO, datamodel=kind)


def shot(stem: str) -> list[str]:
    result = bridge.call(
        URL, TOKEN, TIMEOUT, "screen_capture", capture_id=f"Splash_{stem}", studio_id=STUDIO
    )
    return [str(path) for path in bridge.save_images(result, OUT, stem)]


def status() -> str:
    try:
        return luau(
            """
local players = game:GetService("Players")
local gui = players.LocalPlayer and players.LocalPlayer:FindFirstChild("PlayerGui")
local screen = gui and gui:FindFirstChild("HiddenGemsStart")
if not screen then return "missing" end
local play = screen:FindFirstChild("Play", true)
local loading = screen:FindFirstChild("Loading", true)
return string.format(
    "play=%s visible=%s active=%s loading=%s ready=%s",
    tostring(play ~= nil),
    tostring(play and play.Visible),
    tostring(play and play.Active),
    tostring(loading and loading.Visible),
    tostring(workspace:GetAttribute("WorldReady"))
)
"""
        )
    except Exception as exc:  # the client can still be starting
        return f"error: {exc}"


OUT.mkdir(parents=True, exist_ok=True)
studios = bridge.studios_from_result(bridge.call(URL, TOKEN, TIMEOUT, "list_roblox_studios"))
rows = [row for row in studios if bridge.studio_id_of(row)]
if not rows:
    raise SystemExit("no Studio connected")
STUDIO = bridge.studio_id_of(rows[0])
report: dict[str, object] = {"studio_id": STUDIO, "shots": [], "files": [], "error": None}

# 1. Put the new client page and the server readiness flag into the open place.
screen_source = (ROOT / "projects/hidden-gems/src/client/StartScreen.luau").read_text(
    encoding="utf-8"
)
screen_patch = f"""
local sp = game:GetService("StarterPlayer"):WaitForChild("StarterPlayerScripts")
local client = sp:WaitForChild("Client")
local screen = client:WaitForChild("StartScreen")
screen.Source = {json.dumps(screen_source, ensure_ascii=False)}
return "screen patched"
"""
print("screen:", luau(screen_patch, "Edit")[:200])

boot_patch = """
local server = game:GetService("ServerScriptService"):WaitForChild("Server")
local boot = server:WaitForChild("Boot")
local source = boot.Source
local flag = 'game:GetService("Workspace"):SetAttribute("WorldReady", true)'
local at = string.find(source, flag, 1, true)
if at then
    source = string.sub(source, 1, at - 1) .. string.sub(source, at + #flag)
end
local anchor = string.find(source, "-- Open the store only after the world exists.", 1, true)
if not anchor then return "boot has no store anchor" end
boot.Source = string.sub(source, 1, anchor - 1)
    .. flag .. '\\n\\n'
    .. string.sub(source, anchor)
return "boot flag moved"
"""
print("boot:", luau(boot_patch, "Edit")[:200])
print("save:", bridge.result_text(bridge.call(URL, TOKEN, TIMEOUT, "save_place", studio_id=STUDIO))[:300])

# 2. Start a real playtest and catch the page while the world builds.
print("play:", bridge.result_text(bridge.call(
    URL, TOKEN, TIMEOUT, "start_stop_play", is_start=True, studio_id=STUDIO
))[:300])
deadline = time.monotonic() + 45
seen = False
ready = False
last = ""
while time.monotonic() < deadline:
    last = status()
    if "play=true" in last:
        if not seen:
            seen = True
            report["loading_state"] = last
            report["files"] += shot("01-loading")
            time.sleep(1.1)
            report["loading_late_state"] = status()
            report["files"] += shot("02-loading")
        if "visible=true active=true" in last:
            ready = True
            report["ready_state"] = last
            report["files"] += shot("03-ready")
            break
    time.sleep(0.45)
if not ready:
    report["ready_state"] = status()
    report["files"] += shot("03-ready-timeout")

# 3. Click PLAY only when it is visible and active, then show the real HUD.
button = bridge.text_of(URL, TOKEN, TIMEOUT, bridge.PLAY_BUTTON_CODE, STUDIO)
report["play_button"] = button
coords = bridge.parse_xy(button)
if coords:
    x, y = coords
    bridge.call(
        URL,
        TOKEN,
        TIMEOUT,
        "user_mouse_input",
        actions=[
            {"action": "moveTo", "x": x, "y": y},
            {"action": "mouseButtonClick", "mouse_button": "left"},
        ],
        datamodel_type="Client",
        studio_id=STUDIO,
    )
    report["click"] = f"clicked Play at {x},{y}"
    time.sleep(2.4)
    report["files"] += shot("04-after-play")
else:
    report["click"] = "skipped: Play not found"

console = bridge.result_text(
    bridge.call(URL, TOKEN, TIMEOUT, "get_console_output", studio_id=STUDIO)
)
report["console_tail"] = console[-4000:]
report["console_errors"] = [
    line
    for line in console.splitlines()
    if any(word in line.lower() for word in ("error", "attempt to", "stack begin", "nil"))
]
bridge.call(URL, TOKEN, TIMEOUT, "start_stop_play", is_start=False, studio_id=STUDIO)
(OUT / "capture-report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
for path in report["files"]:
    print(path)
print("done:", len(report["files"]), "files; ready:", ready, "seen:", seen)
