"""Pass 17 round 7: TownFolk floor and clearance rays ignore CanCollide."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "TownFolk.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "TownFolk.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round7(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.floor = self.beta[self.beta.index("local function floorAt"):self.beta.index("local function clearAt")]
        self.clear = self.beta[self.beta.index("local function clearAt"):self.beta.index("local doors")]

    def test_floor_at_respects_collide(self) -> None:
        self.assertIn("params.RespectCanCollide = true", self.floor)
        self.assertIn("params.IgnoreWater = true", self.floor)
        self.assertLess(self.floor.index("params.RespectCanCollide = true"), self.floor.index("workspace:Raycast"))

    def test_clear_at_ignores_non_colliding(self) -> None:
        self.assertIn("p.CanCollide", self.clear)
        self.assertIn("p.Transparency < 1", self.clear)
        self.assertNotIn("return #parts == 0", self.clear)

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
