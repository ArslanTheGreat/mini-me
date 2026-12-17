"""Pass 11 carry round 4: Hoverboard drops the board if the rider dies while mounted."""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "server" / "Hoverboard.luau"


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class MapPass11CarryRound4(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = SRC.read_text(encoding="utf-8")
        self.drop = self.raw[self.raw.index("local function dropBoard(player)"):self.raw.index("function Board.equip(player)")]
        self.equip = self.raw[self.raw.index("function Board.equip(player)"):self.raw.index("function Board.unequip(player)")]

    def test_equip_wires_a_died_cleanup_and_drop_disconnects_it(self) -> None:
        self.assertIn("character = c,", self.equip)
        self.assertIn("hum.Died:Connect(function()", self.equip)
        self.assertIn("riding[player].character == c", self.equip)
        self.assertIn("riding[player].diedConn = diedConn", self.equip)
        self.assertIn("if r.diedConn then", self.drop)
        self.assertIn("r.diedConn:Disconnect()", self.drop)
        self.assertLess(self.drop.index("if r.diedConn then"), self.drop.index("if r.weld then"))

    def test_death_while_mounted_clears_the_board(self) -> None:
        riding = {"p1": {"character": "char1", "model": "board"}}
        attrs = {"HG_Riding": True}

        def drop(player: str) -> None:
            r = riding.pop(player, None)
            if r is None:
                return
            r["model"] = None
            attrs["HG_Riding"] = False

        def on_died(player: str, old_char: str) -> None:
            if player in riding and riding[player]["character"] == old_char:
                drop(player)

        on_died("p1", "char0")
        self.assertIn("p1", riding)
        on_died("p1", "char1")
        self.assertNotIn("p1", riding)
        self.assertFalse(attrs["HG_Riding"])


if __name__ == "__main__":
    unittest.main()
