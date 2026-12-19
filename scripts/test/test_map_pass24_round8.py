"""Map pass 24 round 8: GemGrowth.share multiplies raw E.idleWorkRate and C.rateStep, so a missing rate config errors the Gemkin share row."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
G = ROOT / 'projects/hidden-gems/Server/Top/GemGrowth.luau'
class MapPass24Round8(unittest.TestCase):
    def test_share_config_guards(self) -> None:
        s = G.read_text(encoding="utf-8")
        block = s[s.index("function Growth.share(p,id)"):s.index("-- effect two:")]
        self.assertIn('local rate = if type(E.idleWorkRate) == "number" and E.idleWorkRate == E.idleWorkRate and E.idleWorkRate ~= math.huge and E.idleWorkRate ~= -math.huge then E.idleWorkRate else 0', block)
        self.assertIn('C.rateStep == C.rateStep', block)
        self.assertIn('return rate * (1 + step*Growth.level(p,id))', block)
        self.assertNotIn('return E.idleWorkRate * (1 + C.rateStep*Growth.level(p,id))', block)
