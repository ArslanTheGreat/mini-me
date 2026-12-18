"""Map pass 22 round 13: GemkinMine.activeId indexes cards.met without checking cards and met are tables."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
MINE = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass22Round13(unittest.TestCase):
    def test_active_id_cards_guards(self) -> None:
        s = MINE.read_text(encoding="utf-8")
        self.assertIn('local cards = p and type(p) == "table" and p.cards', s)
        self.assertIn('local party = type(cards) == "table" and cards.party', s)
        self.assertIn('local id = type(party) == "table" and party[1]', s)
        self.assertIn('(type(cards.met) ~= "table" or cards.met[id])', s)
