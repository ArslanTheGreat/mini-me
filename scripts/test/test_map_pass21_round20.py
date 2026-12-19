"""Map pass 21 round 20: GemGrowth.owned calls tonumber on non-number gemkin levels."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
PATHS = [p for p in (ROOT / "projects/hidden-gems/Server/Top/GemGrowth.luau", ROOT / "projects/hidden-gems/Server/GemGrowth.luau") if p.exists()]
class MapPass21Round20(unittest.TestCase):
    def test_gemkin_level_type_checked(self) -> None:
        self.assertTrue(PATHS)
        for path in PATHS:
            s = path.read_text(encoding="utf-8")
            block = s[s.index("function Growth.owned(p)"):s.index("table.sort(ids")]
            self.assertIn('local gemkin = if type(p.gemkin) == "table" then p.gemkin else {}', block)
            self.assertIn('local n = if type(level) == "number" or type(level) == "string" then tonumber(level) else nil', block)
            self.assertNotIn("tonumber(level) and tonumber(level)", block)
