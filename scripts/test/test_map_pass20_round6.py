"""Pass 20 round 6: GuidePanel.openPanel trusts a NaN, infinite, fractional or unknown HG_OpenGuide floor."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "GuidePanel.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Client" / "GuidePanel.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass20Round6(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_open_guide_floor_is_validated(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function validFloor(value): number?", source)
            self.assertIn("if n == nil or n ~= n or n == math.huge or n == -math.huge or n ~= math.floor(n) then", source)
            self.assertIn("if Guidebook.floors[n] == nil then", source)
            self.assertIn("local wanted = validFloor(floor)", source)
            self.assertIn("local wanted = validFloor(open)", source)
            self.assertIn('if type(open) == "number" then', source)
            self.assertIn("openPanel(wanted)", source)
            self.assertNotIn("\tif floor then\n\t\tpage = floor\n\tend", source)

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
