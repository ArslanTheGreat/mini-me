"""Map pass 25 round 12: OreRevamp.setBar passes a raw fraction to math.clamp and calls Cancel on any barTween, so a bad fraction or tween errors the bar update."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass25Round12(unittest.TestCase):
    def test_set_bar_fraction_and_tween_guards(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        block = s[s.index("local function setBar(s, fraction, instant)"):s.index("local function flashBar(s)")]
        self.assertIn('local rawFraction = if type(fraction) == "number" and fraction == fraction and fraction ~= math.huge and fraction ~= -math.huge then fraction else 1', block)
        self.assertIn('local target = UDim2.fromScale(math.clamp(rawFraction, 0, 1), 1)', block)
        self.assertIn('if s.barTween and typeof(s.barTween) == "Instance" then', block)
        self.assertNotIn('math.clamp(fraction or 1, 0, 1)', block)
