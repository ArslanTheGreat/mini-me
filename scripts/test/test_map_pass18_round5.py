"""Pass 18 round 5: a refused ore node gives no pick-tier hint."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "PhysicalMining.luau"
MAP = ROOT / "projects" / "hidden-gems" / "Server" / "PhysicalMining.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass18Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.beta = text(BETA)
        self.map = text(MAP)
        self.beta_strike = self.beta[self.beta.index("function PhysicalMining.strike("):]
        self.map_strike = self.map[self.map.index("function PhysicalMining.strike("):]

    def test_hint_uses_grade_and_pick_table(self) -> None:
        for source in (self.beta, self.map):
            self.assertIn("local function orePickHint(player: Player, node: Model, pick: number): string?", source)
            self.assertIn('node:GetAttribute("GradeNumber")', source)
            self.assertIn("Config.economy and Config.economy.pickByGrade", source)
            self.assertIn("This seam needs %s %s.", source)

    def test_refusal_shows_hint(self) -> None:
        for block in (self.beta_strike, self.map_strike):
            self.assertIn("local hint = orePickHint(player, oreNode, pick)", block)
            self.assertIn('player:SetAttribute("BETA_Toast", hint)', block)
            self.assertIn('player:SetAttribute("BETA_ToastAt", os.clock())', block)
            self.assertIn("return refuse(player, hint)", block)
            self.assertLess(block.index("local hint = orePickHint"), block.index("the ore node %s took no hit"))

    def test_map_copy_matches(self) -> None:
        self.assertEqual(self.map, self.beta)


if __name__ == "__main__":
    unittest.main()
