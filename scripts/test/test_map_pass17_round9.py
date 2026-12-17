"""Pass 17 round 9: CuttingHouse.start floor rays ignore CanCollide."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "CuttingHouse.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "CuttingHouse.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round9(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.start = self.beta[self.beta.index("function CuttingHouse.start()"):]

    def test_start_rays_respect_collide(self) -> None:
        self.assertIn("ray.RespectCanCollide = true", self.start)
        self.assertIn("drop.RespectCanCollide = true", self.start)
        first_ray = self.start.index("workspace:Raycast")
        self.assertLess(self.start.index("ray.RespectCanCollide = true"), first_ray)
        self.assertLess(first_ray, self.start.index("drop.RespectCanCollide = true"))
        self.assertLess(self.start.index("drop.RespectCanCollide = true"), self.start.index("workspace:Raycast", first_ray + 1))

    def test_start_keeps_water_ignore_and_guard(self) -> None:
        self.assertIn("if started then", self.start)
        self.assertIn("ray.IgnoreWater = true", self.start)
        self.assertIn("drop.IgnoreWater = true", self.start)

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
