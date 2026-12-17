"""Pass 20 round 8: SeamFloor trusts a NaN or infinite FloorY attribute into the floor CFrame."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "SeamFloor.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "SeamFloor.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_floor_top_uses_finite_number(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function finiteNumber(value)", source)
            self.assertIn('if type(value) == "number" and value == value and value ~= math.huge and value ~= -math.huge then', source)
            self.assertIn("local floorTop = finiteNumber(attr) or existing or seamPos.Y", source)
            self.assertNotIn('local floorTop = if type(attr) == "number" then attr elseif existing then existing else seamPos.Y', source)

    def test_map_keeps_its_map_guard(self) -> None:
        self.assertIn("HG_Beta_PlaceInfo", self.map)
        self.assertEqual(self.map.count("local function finiteNumber(value)"), 1)


if __name__ == "__main__":
    unittest.main()
