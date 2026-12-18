"""Map pass 25 round 10: OreRevamp.paleOf indexes raw E.oreArt.tints and passes any value to Lerp, so a bad tint errors the ore health bar colour."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass25Round10(unittest.TestCase):
    def test_pale_of_config_color_guard(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        block = s[s.index("local function paleOf(q)"):s.index("local function barFor(s)")]
        self.assertIn('local oreArt = if type(E) == "table" and type(E.oreArt) == "table" then E.oreArt else {}', block)
        self.assertIn('local tints = if type(oreArt.tints) == "table" then oreArt.tints else {}', block)
        self.assertIn('if typeof(tint) ~= "Color3" then', block)
        self.assertIn('return BAR_PALE:Lerp(tint, 0.35)', block)
        self.assertNotIn('BAR_PALE:Lerp((E.oreArt and E.oreArt.tints and E.oreArt.tints[q]) or BAR_PALE, 0.35)', block)
