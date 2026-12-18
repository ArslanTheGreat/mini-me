"""Map pass 24 round 7: GemGrowth.cost reads raw C.maxLevel and C.levelCost, so a missing config or non-number cost errors the Gemkin cost row."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass24Round7(unittest.TestCase):
    def test_cost_config_guards(self) -> None:
        s = G.read_text(encoding="utf-8")
        block = s[s.index("function Growth.cost(p,id)"):s.index("-- effect one:")]
        self.assertIn('local maxLevel = if type(rawMax) == "number" and rawMax == rawMax and rawMax == math.floor(rawMax) and rawMax > 0 then rawMax else 5', block)
        self.assertIn('if level >= maxLevel then return nil end', block)
        self.assertIn('if type(C) ~= "table" or type(C.levelCost) ~= "table" then return nil end', block)
        self.assertIn('return math.floor(rawCost)', block)
