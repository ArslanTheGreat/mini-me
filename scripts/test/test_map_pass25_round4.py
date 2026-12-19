"""Map pass 25 round 4: GemGrowth.owned reads raw p.inventory on a non-table profile, so a corrupt profile errors the Gemkin owned list."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass25Round4(unittest.TestCase):
    def test_owned_profile_table_guard(self) -> None:
        s = G.read_text(encoding="utf-8")
        block = s[s.index("function Growth.owned(p)"):s.index("local gemkin =")]
        self.assertIn('if type(p) ~= "table" then\n\t\treturn {}\n\tend', block)
        self.assertLess(block.index('if type(p) ~= "table"'), block.index("for key in"), block)
