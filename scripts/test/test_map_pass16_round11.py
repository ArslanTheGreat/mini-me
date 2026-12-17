"""Pass 16 round 11: RusticLook.groundAt rays ignore CanCollide and treat non-colliding decoration as ground."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "RusticLook.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "RusticLook.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.blocks = []
        for path in FILES:
            raw = path.read_text(encoding="utf-8")
            self.blocks.append(raw[raw.index("local rayParams = RaycastParams.new()"):raw.index("-- Is this box clear")])

    def test_ground_ray_respects_can_collide(self) -> None:
        for block in self.blocks:
            self.assertIn("rayParams.RespectCanCollide = true", block)
            self.assertLess(block.index("rayParams.IgnoreWater = true"), block.index("rayParams.RespectCanCollide = true"))
            self.assertLess(block.index("rayParams.RespectCanCollide = true"), block.index("local function groundAt"))

    def test_ground_at_still_skips_invisible_parts(self) -> None:
        for block in self.blocks:
            self.assertIn("if hit.Transparency > 0.55 or hit.CanQuery == false then", block)
            self.assertIn("rayParams.FilterDescendantsInstances = ignore", block)

    def test_non_colliding_decor_is_not_ground_simulation(self) -> None:
        for block in self.blocks:
            self.assertIn("rayParams.RespectCanCollide = true", block)
            hits = [("leaf", 20.0, False), ("street", 12.0, True)]
            chosen = next(y for _, y, collide in hits if collide)
            self.assertEqual(12.0, chosen)


if __name__ == "__main__":
    unittest.main()
