"""Pass 20 round 19: People.walkLoop trusts NaN, infinite or negative speed into Humanoid.WalkSpeed."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "People.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "People.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round19(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_walk_speed_is_finite_positive(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("function People.walkLoop(model: Model, waypoints: { Vector3 }, speed: number?)"):source.index("-- the bubble boards, the look-at and the walkers")]
            self.assertIn("local rate = tonumber(speed)", block)
            self.assertIn("if rate == nil or rate ~= rate or rate == math.huge or rate == -math.huge or rate <= 0 then", block)
            self.assertIn("rate = 5", block)
            self.assertIn("humanoid.WalkSpeed = rate", block)
            self.assertNotIn("humanoid.WalkSpeed = speed or 5", block)
            self.assertLess(block.index('if type(waypoints) ~= "table" or #waypoints < 2 then'), block.index("place(model, CFrame.lookAt(waypoints[1], waypoints[2]))"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
