#!/usr/bin/env python3
"""Pass 160 proof: push the juice into BETA, Play, take one picture per effect, then put the place back.

The place is NOT saved. The two instances this script makes are destroyed at the end, so the saved place keeps
the state the studio chat left it in.
"""
from __future__ import annotations

import base64
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import beta_bridge  # noqa: E402
import beta_push  # noqa: E402

OUT = ROOT / "projects" / "hidden-gems-beta" / "captures" / "p160"
OUT.mkdir(parents=True, exist_ok=True)

SHARED = "ReplicatedStorage.Shared.PickaxeJuice"
CLIENT = "StarterPlayer.StarterPlayerScripts.BetaClient.PickaxeJuiceClient"


def mode() -> str:
    listing = str(beta_bridge.call("list_roblox_studios", 20))
    import re

    found = re.findall(r'"mode":"(\w+)"', listing)
    return found[0] if found else "?"


def shot(name: str, cam, look) -> None:
    cap = beta_bridge.call(
        "screen_capture", 90, capture_id="p160_" + name,
        camera_position=list(cam), look_at_position=list(look), datamodel_type="Client",
    )
    data = ""
    for block in cap.get("content") or []:
        if block.get("type") == "image" and block.get("data"):
            data = block["data"]
            break
    data = "".join(ch for ch in data if ch not in "\n\r\t ")
    path = OUT / (name + ".png")
    path.write_bytes(base64.b64decode(data))
    print(name, path.stat().st_size)


def server(code: str) -> str:
    return beta_bridge.text("execute_luau", 90, code=code, datamodel_type="Server")[:160]


def client(code: str) -> str:
    return beta_bridge.text("execute_luau", 90, code=code, datamodel_type="Client")[:160]


def create_and_push() -> None:
    create = f'''local shared = game:GetService("ReplicatedStorage"):FindFirstChild("Shared")
local module = shared and shared:FindFirstChild("PickaxeJuice")
if not module then
	module = Instance.new("ModuleScript")
	module.Name = "PickaxeJuice"
	module.Parent = shared
end
local client = game:GetService("StarterPlayer"):FindFirstChild("StarterPlayerScripts"):FindFirstChild("BetaClient")
local script_ = client and client:FindFirstChild("PickaxeJuiceClient")
if not script_ then
	script_ = Instance.new("LocalScript")
	script_.Name = "PickaxeJuiceClient"
	script_.Parent = client
end
return "created"'''
    print("create:", beta_bridge.text("execute_luau", 90, code=create, datamodel_type="Edit")[:80])
    for rel, place in (("shared/PickaxeJuice.luau", SHARED), ("client/PickaxeJuiceClient.luau", CLIENT)):
        print(place, beta_push.push(place, (ROOT / "projects" / "hidden-gems-beta" / "src" / rel).read_text()))


def remove() -> None:
    code = '''local shared = game:GetService("ReplicatedStorage"):FindFirstChild("Shared")
local module = shared and shared:FindFirstChild("PickaxeJuice")
if module then module:Destroy() end
local client = game:GetService("StarterPlayer"):FindFirstChild("StarterPlayerScripts"):FindFirstChild("BetaClient")
local script_ = client and client:FindFirstChild("PickaxeJuiceClient")
if script_ then script_:Destroy() end
return "removed"'''
    try:
        print("remove:", beta_bridge.text("execute_luau", 90, code=code, datamodel_type="Edit")[:80])
    except Exception as exc:  # noqa: BLE001
        print("remove failed:", str(exc)[:120])


if __name__ == "__main__":
    print("mode", mode())
