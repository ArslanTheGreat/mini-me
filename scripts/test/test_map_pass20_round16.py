"""Pass 20 round 16: map HG_TravelDoors groundAt ray lacks RespectCanCollide and IgnoreWater."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "Top" / "HG_TravelDoors.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


class MapPass20Round16(unittest.TestCase):
    def setUp(self) -> None:
        self.source = text(MAP)
        self.ground = self.source[self.source.index("local function groundAt"):self.source.index("local function buildDoor")]

    def test_ground_ray_respects_solid_ground_and_water(self) -> None:
        self.assertIn("ray.RespectCanCollide = true", self.ground)
        self.assertIn("ray.IgnoreWater = true", self.ground)
        self.assertLess(self.ground.index("ray.RespectCanCollide = true"), self.ground.index("workspace:Raycast"))
        self.assertLess(self.ground.index("ray.IgnoreWater = true"), self.ground.index("workspace:Raycast"))

    def test_door_settings_are_unchanged(self) -> None:
        self.assertIn("Vector3.new(4022, 0.6, 802)", self.source)
        self.assertIn("Vector3.new(-7, 1.9, 4)", self.source)
        self.assertIn("attempts = 5", self.source)


if __name__ == "__main__":
    unittest.main()
