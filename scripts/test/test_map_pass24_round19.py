"""Map pass 24 round 19: OreRevamp.fractionOf compares raw s.seamHealth and s.health, so a non-table state or non-number health errors every ore hit bar update."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass24Round19(unittest.TestCase):
    def test_fraction_of_state_guards(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        block = s[s.index("local function fractionOf(s)"):s.index("local function reset(s)")]
        self.assertIn('if type(s) ~= "table" then\n\t\treturn 0\n\tend', block)
        self.assertIn('if type(seamHealth) ~= "number" or seamHealth ~= seamHealth or seamHealth <= 0 or seamHealth == math.huge then', block)
        self.assertIn('if type(health) ~= "number" or health ~= health or health == math.huge or health == -math.huge then', block)
        self.assertNotIn('if not s.seamHealth or s.seamHealth <= 0 then', block)
