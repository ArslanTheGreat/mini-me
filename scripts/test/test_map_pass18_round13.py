"""Pass 18 round 13: TravelDoors groundAt ray can hit water instead of the floor."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round13(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_ground_ray_ignores_water(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("local function groundAt"):source.index("-- One part of a door")]
            self.assertIn("ray.IgnoreWater = true", block)
            self.assertLess(block.index("ray.IgnoreWater = true"), block.index("workspace:Raycast"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
