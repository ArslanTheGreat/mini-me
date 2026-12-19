"""Map pass 24 round 1: Guide.unlocked reads p.guide on a non-table profile and errors the guidebook page list."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
GUIDE = ROOT / 'projects/hidden-gems/Server/Guide.luau'
class MapPass24Round1(unittest.TestCase):
    def test_unlocked_profile_table_guard(self) -> None:
        s = GUIDE.read_text(encoding="utf-8")
        block = s[s.index("local function unlocked(p, floor)"):s.index("-- the girls she holds")]
        self.assertIn('if type(p) ~= "table" then\n\t\treturn false\n\tend\n\tlocal book = p.guide', block)
        self.assertLess(block.index('if type(p) ~= "table"'), block.index("local book = p.guide"))
