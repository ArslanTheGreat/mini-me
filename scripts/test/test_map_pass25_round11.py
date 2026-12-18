"""Map pass 25 round 11: OreRevamp.barFor reads raw oreBar width/height, oreReach and oreArt rock, so a bad bar config errors the ore health bar build."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass25Round11(unittest.TestCase):
    def test_bar_for_config_and_state_guards(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        block = s[s.index("local function barFor(s)"):s.index("local function setBar(s, fraction, instant)")]
        self.assertIn('if type(s) ~= "table" then\n\t\treturn nil\n\tend', block)
        self.assertIn('local width = if type(rawWidth) == "number" and rawWidth == rawWidth and rawWidth > 0 then rawWidth else 74', block)
        self.assertIn('local height = if type(rawHeight) == "number" and rawHeight == rawHeight and rawHeight > 0 then rawHeight else 9', block)
        self.assertIn('gui.MaxDistance = reach + 4', block)
        self.assertIn('frame.BackgroundColor3 = if typeof(oreArt.rock) == "Color3" then oreArt.rock else BAR_PALE', block)
        self.assertNotIn('local width = (E.oreBar and E.oreBar.width) or 74', block)
