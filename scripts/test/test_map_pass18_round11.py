"""Pass 18 round 11: FallSave hasGround counts rock overhead or deep void as floor."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "FallSave.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "FallSave.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round11(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_has_ground_checks_the_floor_band(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("local function hasGround(cf: CFrame, character): boolean"):source.index("local function nearestSafeGround")]
            self.assertIn("cf.Position.Y - 3", block)
            self.assertIn("Vector3.new(2.5, 4, 2.5)", block)
            self.assertNotIn("cf.Position.Y - 9", block)
            self.assertNotIn("Vector3.new(2.5, 20, 2.5)", block)

    def test_map_lost_meridian_spots_survive(self) -> None:
        self.assertIn("Lost Meridian", self.map)


if __name__ == "__main__":
    unittest.main()
