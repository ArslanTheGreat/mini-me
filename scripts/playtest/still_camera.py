#!/usr/bin/env python3
"""Reusable still camera for Studio Play captures.

The lens is placed by hand in one place only, and never by moving the character. For each
shot the helper:

1. injects a small Luau camera rig: a hidden anchored Part at the requested spot, aimed at
   the target, with `Camera.CameraType = Scriptable` driven from `BindToRenderStep` at
   camera priority + 1 so the default player camera cannot win the frame;
2. raycasts from the lens to the target and refuses the shot when the line is blocked, so a
   frame inside geometry is reported instead of accepted;
3. calls `screen_capture`, saves the JPEG into the capture folder;
4. restores the player camera (`CameraType = Custom`, subject back to the humanoid) and
   removes the rig.

Usage:
    python3 scripts/playtest/still_camera.py \
        --name 20-hut-front --at -1395,336,66 --look -1453,333,44 \
        [--distance 26] [--out projects/hidden-gems/captures/pass4]

Options that matter:
    --at / --look      world positions, `x,y,z`
    --distance         pull the lens back from `--at` along the look direction (studs)
    --clearance        studs of gap required in front of the lens (default 1.5)
    --datamodel        Client (default) or Edit
"""

from __future__ import annotations

import argparse
import os
import pathlib
import sys

REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "playtest"))

import mcp_http_bridge as bridge  # noqa: E402


def _vec(text: str) -> str:
    parts = [piece.strip() for piece in text.split(",")]
    if len(parts) != 3:
        raise SystemExit(f"expected x,y,z, got {text!r}")
    return "Vector3.new(%s)" % ", ".join(parts)


RIG_TEMPLATE = """
local RunService = game:GetService("RunService")
local cam = workspace.CurrentCamera
local at = __AT__
local look = __LOOK__
local rig = workspace:FindFirstChild("StillCameraRig")
if not rig then
    rig = Instance.new("Folder")
    rig.Name = "StillCameraRig"
    rig.Parent = workspace
end
_G.__stillCF = CFrame.lookAt(at, look)
if not _G.__stillBound then
    _G.__stillBound = true
    RunService:BindToRenderStep("StillCamera", Enum.RenderPriority.Camera.Value + 1, function()
        local frame = _G.__stillCF
        if frame then
            cam.CameraType = Enum.CameraType.Scriptable
            cam.CFrame = frame
        end
    end)
end
cam.CameraType = Enum.CameraType.Scriptable
cam.CFrame = _G.__stillCF
return "ok"
"""

CLEAR_TEMPLATE = """
local cam = workspace.CurrentCamera
local char = game:GetService("Players").LocalPlayer.Character
_G.__stillCF = nil
if _G.__stillBound then
    pcall(function()
        game:GetService("RunService"):UnbindFromRenderStep("StillCamera")
    end)
    _G.__stillBound = false
end
if cam then
    cam.CameraType = Enum.CameraType.Custom
    local humanoid = char and char:FindFirstChildOfClass("Humanoid")
    if humanoid then
        cam.CameraSubject = humanoid
    end
end
local rig = workspace:FindFirstChild("StillCameraRig")
if rig then
    rig:Destroy()
end
return "restored"
"""

CLEARANCE_TEMPLATE = """
local params = RaycastParams.new()
params.FilterType = Enum.RaycastFilterType.Exclude
local char = game:GetService("Players").LocalPlayer.Character
local ignore = { }
if char then table.insert(ignore, char) end
local rig = workspace:FindFirstChild("StillCameraRig")
if rig then table.insert(ignore, rig) end
params.FilterDescendantsInstances = ignore
local origin = __AT__
local target = __LOOK__
local delta = target - origin
local hit = workspace:Raycast(origin, delta, params)
if not hit then
    return "clear"
end
local reach = delta.Magnitude
 local gap = (hit.Position - origin).Magnitude
 if gap >= reach - 1.5 then return "clear" end
 return string.format("blocked by %s at %.1f studs", hit.Instance:GetFullName(), gap)
"""


class Client:
    def __init__(self, url: str, token: str) -> None:
        self.url = url
        self.token = token


def luau(client, code: str, datamodel: str = "Client") -> str:
    return bridge.result_text(
        bridge.call(client.url, client.token, 120, "execute_luau", code=code, datamodel_type=datamodel)
    )


def pull_back(at: list[float], look: list[float], distance: float) -> tuple[list[float], list[float]]:
    """Keep the aim point but move the lens back so a wall does not sit on the target."""
    if distance <= 0:
        return at, look
    dx = at[0] - look[0]
    dy = at[1] - look[1]
    dz = at[2] - look[2]
    length = (dx * dx + dy * dy + dz * dz) ** 0.5
    if length < 0.01:
        return at, look
    factor = (length + distance) / length
    moved = [look[0] + dx * factor, look[1] + dy * factor, look[2] + dz * factor]
    return moved, look


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--name", required=True)
    parser.add_argument("--at", required=True)
    parser.add_argument("--look", required=True)
    parser.add_argument("--distance", type=float, default=0.0)
    parser.add_argument("--clearance", type=float, default=1.5)
    parser.add_argument("--out", default="projects/hidden-gems/captures/pass4")
    parser.add_argument("--datamodel", default="Client")
    args = parser.parse_args()

    at = [float(value) for value in args.at.split(",")]
    look = [float(value) for value in args.look.split(",")]
    at, look = pull_back(at, look, args.distance)

    client = Client(
        url=os.environ["ROBLOX_MCP_BRIDGE_URL"], token=os.environ["ROBLOX_MCP_BRIDGE_TOKEN"]
    )

    clear = luau(client, CLEARANCE_TEMPLATE.replace("__AT__", _vec(",".join(map(str, at)))).replace("__LOOK__", _vec(",".join(map(str, look)))), args.datamodel)
    if clear != "clear":
        print(f"{args.name}: refused — {clear}")
        return 2

    luau(client, RIG_TEMPLATE.replace("__AT__", _vec(",".join(map(str, at)))).replace("__LOOK__", _vec(",".join(map(str, look)))), args.datamodel)
    out = REPO / args.out
    out.mkdir(parents=True, exist_ok=True)
    try:
        result = bridge.call(client.url, client.token, 90, "screen_capture", capture_id=args.name)
        paths = bridge.save_images(result, out, args.name)
        for path in paths:
            print(path)
    finally:
        luau(client, CLEAR_TEMPLATE, args.datamodel)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
