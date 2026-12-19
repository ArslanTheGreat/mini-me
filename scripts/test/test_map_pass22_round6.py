"""Map pass 22 round 6: GemGrowth.level indexes a non-table p.gemkin value in the Gemkin screen."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass22Round6(unittest.TestCase):
    def test_level_gemkin_table_guard(self) -> None:
        s = G.read_text(encoding="utf-8")
        self.assertIn('function Growth.level(p,id)\n\tif type(p) ~= "table" or type(p.gemkin) ~= "table" then\n\t\treturn 0\n\tend', s)
