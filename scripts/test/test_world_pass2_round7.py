"""World pass 2 round 7: PhotoHelper.shoot must reject non-finite distance, height and angle."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "PhotoHelper.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "PhotoHelper.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class PhotoHelperFiniteInputTest(unittest.TestCase):
    def test_shoot_parses_finite_distance_height_and_angle(self) -> None:
        for path in (BETA, MAP):
            src = read(path)
            start = src.index("local function shoot(name, distance, height, angle)")
            end = src.index("local tp = target.Position", start)
            block = src[start:end]
            self.assertIn("local function finiteNumber(", src, path)
            # World pass 12 round 4 (4e143368) clamps shot distance and height.
            self.assertIn("distance = math.clamp(finiteNumber(tonumber(distance), 20), 2, 200)", block, path)
            self.assertIn("height = math.clamp(finiteNumber(tonumber(height), 1.6), 0.5, 50)", block, path)
            self.assertIn("angle = math.rad(finiteNumber(tonumber(angle), 0))", block, path)

    def test_both_copies_match_for_the_guard(self) -> None:
        self.assertEqual(read(BETA), read(MAP))


if __name__ == "__main__":
    unittest.main()
