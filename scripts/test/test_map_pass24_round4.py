"""Map pass 24 round 4: Guide.buy assigns p.guide through `or {}` on a non-table value, so a corrupt profile errors the unlock write."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDE = ROOT / 'projects/hidden-gems/Server/Guide.luau'
class MapPass24Round4(unittest.TestCase):
    def test_buy_guide_table_guard(self) -> None:
        s = GUIDE.read_text(encoding="utf-8")
        block = s[s.index("function Guide.buy(player, floor)"):s.index("function Guide.giveStarter(player)")]
        self.assertIn('p.guide = if type(p.guide) == "table" then p.guide else {}', block)
        self.assertIn('p.guide[tostring(floor)] = true', block)
        self.assertNotIn('p.guide = p.guide or {}', block)
