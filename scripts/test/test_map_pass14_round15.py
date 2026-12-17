"""Pass 14 round 15: Hoverboard.equip connects only Humanoid.Died, so a character removed without dying leaves the board and riding entry alive."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server/Hoverboard.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass14Round15(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.equip = self.raw[self.raw.index("function Board.equip("):self.raw.index("function Board.unequip(")]
        self.drop = self.raw[self.raw.index("local function dropBoard("):self.raw.index("function Board.equip(")]
    def test_equip_connects_character_removing(self) -> None:
        self.assertIn("local removeConn", self.equip)
        self.assertIn("player.CharacterRemoving:Connect(function()", self.equip)
        self.assertIn("riding[player].removeConn = removeConn", self.equip)

    def test_drop_board_disconnects_remove_conn(self) -> None:
        self.assertIn("if r.removeConn then", self.drop)
        self.assertLess(self.drop.index("if r.removeConn then"), self.drop.index("if r.weld then"))

    def test_character_removing_simulation(self) -> None:
        self.assertIn("player.CharacterRemoving:Connect(function()", self.equip)
        riding = {"p1": {"character": "c1", "removeConn": True}}
        def removing(player, character):
            r = riding.get(player)
            if r and r["character"] == character:
                riding.pop(player, None)
        removing("p1", "c2")
        self.assertIn("p1", riding)
        removing("p1", "c1")
        self.assertNotIn("p1", riding)

if __name__ == "__main__":
    unittest.main()
