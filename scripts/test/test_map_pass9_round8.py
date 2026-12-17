"""Pass 9 round 8: Hoverboard.equip refuses a dead character."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Hoverboard.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass9Round8(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.equip = self.raw[self.raw.index("function Board.equip(player)"):self.raw.index("function Board.unequip(player)")]

    def test_dead_character_is_refused_before_building_a_board(self) -> None:
        self.assertIn("if hum.Health <= 0 then", self.equip)
        self.assertIn('return false, "dead"', self.equip)
        self.assertLess(self.equip.index("if hum.Health <= 0 then"), self.equip.index("local model, deck = build("))
        self.assertLess(self.equip.index("if not hr or not hum then"), self.equip.index("if hum.Health <= 0 then"))
        self.assertNotIn('player:SetAttribute("HG_Riding", true)', self.equip[:self.equip.index("if hum.Health <= 0 then")])

    def test_dead_refusal_comes_before_already_riding_and_build(self) -> None:
        self.assertLess(self.equip.index('if hum.Health <= 0 then'), self.equip.index("if riding[player] then"))
        self.assertEqual(1, self.equip.count('return false, "dead"'))

    def test_alive_equip_still_mounts(self) -> None:
        self.assertIn('return true, "mounted"', self.equip)
        self.assertIn('player:SetAttribute("HG_Riding", true)', self.equip)
        self.assertLess(self.equip.index("if hum.Health <= 0 then"), self.equip.index("hum.WalkSpeed = BOARD_SPEED"))


if __name__ == "__main__":
    unittest.main()
