"""Map pass 23 round 13: OreRevamp.grade indexes p.cards.met without table checks, so a corrupt team profile errors assign and tickTeam."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass23Round13(unittest.TestCase):
    def test_grade_cards_table_guard(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        self.assertIn('if row and type(p) == "table" and type(p.cards) == "table" and type(p.cards.met) == "table" and p.cards.met[id] then', s)
