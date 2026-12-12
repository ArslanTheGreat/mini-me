#!/usr/bin/env python3
"""pass 139: stand in a cave tier and capture the screen from eye height.

Usage: python3 tools/p139shot.py <tag> [tier|seam ...]
Every shot puts the character in the place first, so the zone light and the swing rig are live,
then captures from the camera position and look point given below.
"""
from __future__ import annotations

import base64
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "scripts" / "playtest"))
sys.path.insert(0, str(ROOT / "tools"))

import beta_bridge  # noqa: E402

OUT = ROOT / "projects" / "hidden-gems-beta" / "captures" / "p139"

# name: (stand, camera, look)
SHOTS = {
    "timber": ((4360, -32, 906), (4360, -29.0, 908), (4360, -29.0, 942)),
    "dark": ((4360, -74, 1006), (4360, -71.0, 1008), (4360, -71.0, 1044)),
    "vault": ((4360, -116, 1106), (4360, -113.0, 1108), (4360, -113.0, 1148)),
    # a seam seen from walk distance: 12 studs off the wall it sits on
    "seam": ((4360, -74, 1018), (4346.0, -71.5, 1018), (4342.0, -72.6, 1018)),
    "seam-timber": ((4352, -32, 918), (4352, -29.5, 918), (4343.0, -30.0, 918)),
}


def stand(at: tuple[float, float, float]) -> None:
    code = (
        "local pl = game:GetService('Players'):GetPlayers()[1]\n"
        "local ch = pl and pl.Character\n"
        "local root = ch and ch:FindFirstChild('HumanoidRootPart')\n"
        "if not root then return 'no character' end\n"
        "-- tell the fall net to forget the ground, or it reads the drop as a fall and sends him to spawn\n"
        "local fc = game:GetService('ServerStorage'):FindFirstChild('FallControl')\n"
        "if fc then fc:Invoke('Forget', pl) end\n"
        f"root.CFrame = CFrame.new({at[0]}, {at[1]}, {at[2]})\n"
        "root.AssemblyLinearVelocity = Vector3.zero\n"
        "return string.format('stood at %.1f,%.1f,%.1f', root.Position.X, root.Position.Y, root.Position.Z)\n"
    )
    return beta_bridge.text("execute_luau", 60, code=code, datamodel_type="Server")


def shot(name: str, camera, look) -> Path:
    result = beta_bridge.call(
        "screen_capture",
        120,
        capture_id=f"p139_{name}",
        camera_position=list(camera),
        look_at_position=list(look),
        datamodel_type="Client",
    )
    data = ""
    for block in result.get("content") or []:
        if block.get("type") == "image" and block.get("data"):
            data = block["data"]
            break
    if not data:
        raise SystemExit(f"no image for {name}: {str(result)[:300]}")
    data = "".join(ch for ch in data if ch not in "\n\r\t ")
    path = OUT / f"{name}.jpg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(base64.b64decode(data))
    return path


def main() -> int:
    tag = sys.argv[1] if len(sys.argv) > 1 else "now"
    names = sys.argv[2:] or list(SHOTS)
    for name in names:
        if name not in SHOTS:
            print("skip", name)
            continue
        at, cam, look = SHOTS[name]
        print(stand(at))
        time.sleep(1.6)
        path = shot(f"{name}-{tag}", cam, look)
        print(name, path.name, path.stat().st_size, "bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
