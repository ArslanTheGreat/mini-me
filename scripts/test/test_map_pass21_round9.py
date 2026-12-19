"""Map pass 21 round 9: GemGrowth.owned loops over p.inventory without checking it is a table."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
PATHS = [p for p in (ROOT / "projects/hidden-gems/Server/Top/GemGrowth.luau", ROOT / "projects/hidden-gems/Server/GemGrowth.luau") if p.exists()]
class MapPass21Round9(unittest.TestCase):
    def test_inventory_table_guard(self) -> None:
        self.assertTrue(PATHS)
        for path in PATHS:
            s = path.read_text(encoding="utf-8")
            block = s[s.index("function Growth.owned(p)"):s.index("local gemkin =")]
            self.assertIn('for key in (if type(p.inventory) == "table" then p.inventory else {}) do', block)
