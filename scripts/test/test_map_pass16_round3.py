"""Pass 16 round 3: FallSave's remembered-ground ray ignores CanCollide and trusts non-colliding decor."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
FILES = [
    ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau",
    ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau",
]


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass16Round3(unittest.TestCase):
    def setUp(self) -> None:
        self.texts = [p.read_text(encoding="utf-8").replace("\r\n", "\n") for p in FILES]

    def test_raycast_params_respect_can_collide(self) -> None:
        for text in self.texts:
            block = text[text.index("local params = RaycastParams.new()"):text.index("local overlapParams")]
            self.assertIn("params.RespectCanCollide = true", block)
            self.assertLess(block.index("params.IgnoreWater = true"), block.index("params.RespectCanCollide = true"))

    def test_remembered_ground_ray_uses_the_checked_params(self) -> None:
        for text in self.texts:
            ray = "workspace:Raycast(root.Position, Vector3.new(0, -REACH, 0), params)"
            self.assertIn(ray, text)
            self.assertLess(text.index("params.RespectCanCollide = true"), text.index(ray))

    def test_overlap_column_still_exists_for_rescue(self) -> None:
        for text in self.texts:
            self.assertIn("overlapParams.RespectCanCollide = true", text)
            self.assertIn("workspace:GetPartBoundsInBox", text)


if __name__ == "__main__":
    unittest.main()
