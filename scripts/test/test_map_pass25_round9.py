"""Map pass 25 round 9: GemkinMine.cutsText indexes raw E.qualityHits, G.rateGrade and Config.gradeNames, so a bad config errors the Gemkin card line."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
M = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass25Round9(unittest.TestCase):
    def test_cuts_text_config_guards(self) -> None:
        s = M.read_text(encoding="utf-8")
        block = s[s.index("function GemkinMine.cutsText(p, id)"):s.index("return GemkinMine")]
        self.assertIn('local hits = if type(E.qualityHits) == "table" and #E.qualityHits > 0 then E.qualityHits else { 3, 6, 8, 12, 16 }', block)
        self.assertIn('local rawGrade = if type(G.rateGrade) == "number" and G.rateGrade == G.rateGrade', block)
        self.assertIn('local hitsForGrade = hits[grade]', block)
        self.assertIn('type(swing.progress) ~= "number"', block)
        self.assertIn('local names = if type(Config.gradeNames) == "table" then Config.gradeNames else {}', block)
        self.assertNotIn('math.clamp(G.rateGrade or 3, 1, #E.qualityHits)', block)
        self.assertNotIn('E.qualityHits[grade]', block)
