"""World pass 2 round 17: SeamFloor BETA must share the started/FloorY/floorParams/top-flush fix."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamFloor.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "SeamFloor.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class SeamFloorTopFixTest(unittest.TestCase):
    def test_shared_floor_top_params_and_geometry(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("local function floorParams(exclude): RaycastParams", src, path)
            self.assertIn("params.RespectCanCollide = true", src, path)
            self.assertIn("local function finiteNumber(value)", src, path)
            self.assertIn('local attr = seam.Parent and seam.Parent:GetAttribute("FloorY")', src, path)
            # Map pass 19 round 7 (37c53c6c): the FloorY attribute is cleared to nil when non-finite,
            # then floorTop takes the number or falls back to existing ground or the seam position.
            self.assertIn("if type(attr) ~= \"number\" or attr ~= attr or attr == math.huge or attr == -math.huge then", src, path)
            self.assertIn("local floorTop = if type(attr) == \"number\" then attr elseif existing then existing else seamPos.Y", src, path)
            self.assertIn("local params = floorParams({ seam.Parent })", src, path)
            self.assertIn("workspace:Raycast(Vector3.new(seamPos.X - 2, seamPos.Y + 2, seamPos.Z), Vector3.new(0, -30, 0), params)", src, path)
            self.assertIn("local hit = workspace:Raycast(stand, Vector3.new(0, -12, 0), params)", src, path)
            self.assertIn('part("Seam floor", CFrame.new(cx, floorTop - 1.0, cz)', src, path)
            self.assertIn('part("Seam landing", CFrame.new(cx, floorTop - 0.2, cz)', src, path)
            self.assertIn('part("Seam step " .. i, CFrame.new(cx + 14 - i * 3.5, floorTop + i * 0.9 - 0.1, cz)', src, path)
            self.assertIn('part("Seam lip", CFrame.new(cx + off.X, floorTop + 0.7, cz + off.Z)', src, path)

    def test_started_guard_existing_floor_skip_and_map_only_guard(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("local started = false", src, path)
            start = src.index("function SeamFloor.start()")
            body = src[start:]
            self.assertIn("if started then", body, path)
            self.assertLess(body.index("if started then"), body.index('workspace:FindFirstChild("HG_SeamFloor")'), path)
            self.assertIn("if existing and math.abs(existing - floorTop) <= 1.0 then", body, path)
            self.assertIn("no extra slab needed", body, path)
            self.assertIn("started = true", body, path)
        self.assertIn("HG_Beta_PlaceInfo", read(MAP))
        self.assertNotIn("HG_Beta_PlaceInfo", read(BETA))


if __name__ == "__main__":
    unittest.main()
