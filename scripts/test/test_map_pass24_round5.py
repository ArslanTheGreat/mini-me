"""Map pass 24 round 5: Guide.giveStarter writes profile tables through `or {}` without checking table types, so a corrupt profile errors the free first girl."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDE = ROOT / 'projects/hidden-gems/Server/Guide.luau'
class MapPass24Round5(unittest.TestCase):
    def test_give_starter_table_guards(self) -> None:
        s = GUIDE.read_text(encoding="utf-8")
        block = s[s.index("function Guide.giveStarter(player)"):s.index("function Guide.start()")]
        self.assertIn('if type(p) ~= "table" then\n\t\t\ttask.wait(0.5)\n\t\t\tcontinue\n\t\tend', block)
        self.assertIn('if type(p.inventory) ~= "table" then p.inventory = {} end', block)
        self.assertIn('if type(p.gemkin) ~= "table" then p.gemkin = {} end', block)
        self.assertIn('if type(p.cards) ~= "table" then p.cards = {} end', block)
        self.assertIn('if type(p.cards.met) ~= "table" then p.cards.met = {} end', block)
        self.assertIn('if type(p.cards.party) ~= "table" then p.cards.party = {} end', block)
        self.assertNotIn('p.cards = p.cards or {}', block)
