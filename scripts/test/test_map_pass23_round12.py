"""Map pass 23 round 12: OreRevamp.payRoll writes p.cards and p.cards.met after a copy roll without checking p is a table, so a nil or bad profile errors the reward."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass23Round12(unittest.TestCase):
    def test_pay_roll_profile_cards_guard(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        self.assertIn('if type(p) == "table" then\n\t\t\t\t\tp.cards = if type(p.cards) == "table" then p.cards else {}', s)
        self.assertIn('p.cards.met = if type(p.cards.met) == "table" then p.cards.met else {}', s)
        self.assertNotIn('p.cards = p.cards or {}\n\t\t\t\tp.cards.met = p.cards.met or {}', s)
