"""Map pass 20 round 5: grade III map nodes lack Quality; OreRevamp must fall back to GradeNumber/Grade."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / "projects/hidden-gems/Server/Top/OreRevamp.luau"
class MapPass20Round5(unittest.TestCase):
    def setUp(self) -> None:
        self.s = ORE.read_text(encoding="utf-8")
    def test_quality_reads_grade_fallback(self) -> None:
        block = self.s[self.s.index("local function gradeNumber(letter)"):self.s.index("local function near(player, t)")]
        self.assertIn('m:GetAttribute("GradeNumber")', block)
        self.assertIn('m:GetAttribute("Grade")', block)
        self.assertIn('local raw = m and m:GetAttribute("Quality")', block)
        self.assertIn("local n = numberAttr(raw)", block)
    def test_grade_iii_pick_note_and_pick_guard(self) -> None:
        self.assertIn("III pick 3, IV pick 4, V pick 5", self.s)
        hit = self.s[self.s.index("function Ore.hit(player,m)"):]
        self.assertIn("local rawNeed = E.pickByGrade and E.pickByGrade[q]", hit)
        self.assertIn("local pickNeed = tonumber(rawNeed) or 1", hit)
        self.assertIn("if pickNeed ~= pickNeed or pickNeed == math.huge or pickNeed == -math.huge or pickNeed < 1 then", hit)
        self.assertIn("pickNeed = math.floor(pickNeed)", hit)
