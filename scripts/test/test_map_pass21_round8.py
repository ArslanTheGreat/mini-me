"""Map pass 21 round 8: GemGrowth.copiesOf returns an unvalidated copy count from the inventory."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
PATHS = [p for p in (ROOT / "projects/hidden-gems/Server/Top/GemGrowth.luau", ROOT / "projects/hidden-gems/Server/GemGrowth.luau") if p.exists()]
class MapPass21Round8(unittest.TestCase):
    def test_copy_count_finite_whole(self) -> None:
        self.assertTrue(PATHS)
        for path in PATHS:
            s = path.read_text(encoding="utf-8")
            block = s[s.index("local function copiesOf(p,id)"):s.index("-- A step (a level)")]
            self.assertIn('local value = p.inventory["copy:"..id]', block)
            self.assertIn('if type(value) ~= "number" or value ~= value or value == math.huge or value == -math.huge or value < 0 then', block)
            self.assertIn("return math.floor(value)", block)
