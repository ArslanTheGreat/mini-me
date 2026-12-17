"""World pass 2 round 15: ServerGuard spawn ray and floor plate must respect collision and ignore water."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "ServerGuard.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "ServerGuard.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class ServerGuardSpawnRayTest(unittest.TestCase):
    def test_spawn_ray_and_floor_plate_are_solid_and_queryable(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local params = RaycastParams.new()")
            end = src.index("local board = Instance.new", start) if "local board = Instance.new" in src[start:] else src.index("local function ", start + 10)
            block = src[start:end]
            self.assertIn("params.RespectCanCollide = true", block, path)
            self.assertIn("params.IgnoreWater = true", block, path)
            self.assertIn("plate.CanCollide = true", block, path)
            self.assertIn("plate.CanQuery = true", block, path)
            self.assertIn("plate.CanTouch = false", block, path)
            self.assertIn("plate.CFrame = CFrame.new(good.Position.X, floorY - 0.5, good.Position.Z)", block, path)

    def test_both_copies_have_the_floor_plate_guard(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            self.assertIn("HG_SpawnFloor", src, path)
            self.assertIn("spawn levelled:", src, path)


if __name__ == "__main__":
    unittest.main()
