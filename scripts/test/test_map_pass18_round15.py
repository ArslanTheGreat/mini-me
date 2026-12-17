"""Pass 18 round 15: OreNodes.dress never writes Pick from the grade pick table."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "OreNodes.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "OreNodes.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)

    def test_dress_sets_pick_default(self) -> None:
        for source in (self.beta, self.map):
            block = source[source.index("function OreNodes.dress("):source.index("-- Adopt every map folder")]
            self.assertIn('if node:GetAttribute("Pick") == nil then', block)
            self.assertIn("Config.economy and Config.economy.pickByGrade", block)
            self.assertIn('node:SetAttribute("Pick", math.max(1, math.floor(need)))', block)
            self.assertLess(block.index('node:SetAttribute("GradeNumber", number)'), block.index('node:SetAttribute("Pick"'))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
