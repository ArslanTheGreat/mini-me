"""Map pass 24 round 9: GemGrowth.row copies raw C.maxLevel, C.rateStep and C.refillStep into the screen row, so a bad outfitters config errors the Gemkin card."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass24Round9(unittest.TestCase):
    def test_row_config_guards(self) -> None:
        s = G.read_text(encoding="utf-8")
        block = s[s.index("function Growth.row(p,id)"):s.index("function Growth.owned(p)")]
        self.assertIn('local maxLevel = if type(rawMax) == "number" and rawMax == rawMax and rawMax == math.floor(rawMax) and rawMax > 0 then rawMax else 5', block)
        self.assertIn('local rateStep = if type(C) == "table" and type(C.rateStep) == "number"', block)
        self.assertIn('local refillStep = if type(C) == "table" and type(C.refillStep) == "number"', block)
        self.assertIn('maxLevel = maxLevel,', block)
        self.assertIn('share = rateStep*level,', block)
        self.assertIn('refill = refillStep*level,', block)
        self.assertNotIn('maxLevel = C.maxLevel,', block)
