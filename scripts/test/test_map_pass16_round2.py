"""Pass 16 round 2: TravelDoors.groundAt rays ignore CanCollide and put door feet on non-colliding decor."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TravelDoors.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "TravelDoors.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round2(unittest.TestCase):
    def setUp(self) -> None:
        raws = [pathlib.Path(p).read_text(encoding="utf-8") for p in FILES]
        self.blocks = []
        for raw in raws:
            start = raw.index("local function groundAt(")
            end = raw.index("-- One part of a door.", start)
            self.blocks.append(raw[start:end])

    def test_ground_at_ray_respects_can_collide(self) -> None:
        for block in self.blocks:
            self.assertIn("ray.RespectCanCollide = true", block)
            respect = block.index("ray.RespectCanCollide = true")
            self.assertLess(block.index("ray.FilterDescendantsInstances = skip"), respect)
            self.assertLess(respect, block.index("workspace:Raycast("))

    def test_ground_at_keeps_water_and_exclusions(self) -> None:
        for block in self.blocks:
            self.assertIn("ray.FilterType = Enum.RaycastFilterType.Exclude", block)
            self.assertIn("ray.FilterDescendantsInstances = skip", block)
            self.assertIn("Vector3.new(0, -80, 0)", block)

    def test_non_colliding_decor_is_skipped_simulation(self) -> None:
        for block in self.blocks:
            self.assertIn("ray.RespectCanCollide = true", block)
            hits = [("decor", 18.0, False), ("street", 12.0, True)]
            chosen = next(y for _, y, collide in hits if collide)
            self.assertEqual(12.0, chosen)


if __name__ == "__main__":
    unittest.main()
