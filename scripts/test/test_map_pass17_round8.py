"""Pass 17 round 8: People.place floor ray ignores CanCollide."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "People.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "People.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass17Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.place = self.beta[self.beta.index("local function place(model: Model, floorCF: CFrame)"):self.beta.index("People.place = place")]

    def test_place_respects_collide(self) -> None:
        self.assertIn("params.RespectCanCollide = true", self.place)
        self.assertLess(self.place.index("params.RespectCanCollide = true"), self.place.index("workspace:Raycast"))

    def test_place_keeps_water_ignore(self) -> None:
        self.assertIn("params.IgnoreWater = true", self.place)
        self.assertIn("math.abs(hit.Position.Y - floorY) <= 4", self.place)

    def test_map_copy_matches_beta(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
