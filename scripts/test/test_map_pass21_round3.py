"""Map pass 21 round 3: OreArt.dress trusts grade q as an index into the ore art tables."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ART = ROOT / "projects/hidden-gems/Server/Top/OreArt.luau"
class MapPass21Round3(unittest.TestCase):
    def test_grade_index_clamped(self) -> None:
        s = ART.read_text(encoding="utf-8")
        self.assertIn("local function validGrade(q)", s)
        dress = s[s.index("function Art.dress(m,t,q)"):s.index("local rock")]
        self.assertIn("q=validGrade(q)", dress)
        helper = s[s.index("local function validGrade(q)"):s.index("function Art.dress")]
        self.assertIn('if type(q) ~= "number" or q ~= q or q == math.huge or q == -math.huge then', helper)
        self.assertIn("math.clamp(math.floor(q), 1, #E.quality)", helper)
