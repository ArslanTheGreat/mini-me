"""Map pass 25 round 6: GemGrowth.bag concatenates raw core variant and grade values, so a non-string variant or gradeName errors the bag view."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass25Round6(unittest.TestCase):
    def test_bag_core_text_guards(self) -> None:
        s = G.read_text(encoding="utf-8")
        block = s[s.index("function Growth.bag(p)"):s.index("-- ---------------------------------------------------------------- the screen")]
        self.assertIn('local rawVariant = core.variant or core.Variant', block)
        self.assertIn('local rawGrade = core.gradeName', block)
        self.assertIn('local key = variant .. " · " .. (gradeName or "—")', block)
        self.assertNotIn('local key=(core.variant or core.Variant or "Core")..', block)
