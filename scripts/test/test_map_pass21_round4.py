"""Map pass 21 round 4: OreRevamp.qualityOf calls tonumber on non-number Quality/GradeNumber attributes."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / "projects/hidden-gems/Server/Top/OreRevamp.luau"
class MapPass21Round4(unittest.TestCase):
    def test_quality_and_grade_number_safe(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        self.assertIn("local function numberAttr(v)", s)
        q = s[s.index("local function qualityOf(m)"):s.index("local function near(player, t)")]
        self.assertIn("local n = numberAttr(raw)", q)
        self.assertIn('local gn = numberAttr(m and m:GetAttribute("GradeNumber"))', q)
        helper = s[s.index("local function numberAttr(v)"):]
        self.assertIn('if type(v) == "string" then', helper)
