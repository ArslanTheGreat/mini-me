"""World pass 2 round 9: PhotoHelper floorUnder ray must ignore water."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoHelper.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "PhotoHelper.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class PhotoFloorWaterTest(unittest.TestCase):
    def test_floor_ray_ignores_water_and_respects_collision(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function floorUnder(x, z, fromY, fallbackY)")
            end = src.index("local function releaseCamera()", start)
            block = src[start:end]
            self.assertIn("params.RespectCanCollide = true", block, path)
            self.assertIn("params.IgnoreWater = true", block, path)
            self.assertIn("return hit and hit.Position.Y or (fallbackY or fromY)", block, path)

    def test_both_copies_match_for_the_guard(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
