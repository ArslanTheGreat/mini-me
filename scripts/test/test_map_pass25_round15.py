"""Map pass 25 round 15: OreBreak.tumble reads slab.Parent and from/land/spin operands without type checks, so a bad slab, frame or spin errors the tumble loop."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BRK = ROOT / 'projects/hidden-gems/Server/Top/OreBreak.luau'
class MapPass25Round15(unittest.TestCase):
    def test_tumble_operand_guards(self) -> None:
        s = BRK.read_text(encoding="utf-8")
        block = s[s.index("local function tumble(slab, from, land, spin, seconds, onLand)"):s.index("local active = {}")]
        self.assertIn('if typeof(slab) ~= "Instance" or typeof(from) ~= "CFrame" or typeof(land) ~= "CFrame" or typeof(spin) ~= "Vector3" then\n\t\treturn\n\tend', block)
        self.assertIn('local stepSeconds = if type(seconds) == "number" and seconds == seconds and seconds > 0 and seconds ~= math.huge then seconds else TUMBLE', block)
        self.assertLess(block.index('typeof(slab) ~= "Instance"'), block.index('while true do'))
