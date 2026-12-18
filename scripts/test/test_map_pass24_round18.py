"""Map pass 24 round 18: OreRevamp.seamHealthOf reads raw E.oreHealth and E.qualitySeams, so a missing config or non-number seam count errors the ore reset."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
ORE = ROOT / 'projects/hidden-gems/Server/Top/OreRevamp.luau'
class MapPass24Round18(unittest.TestCase):
    def test_seam_health_config_guards(self) -> None:
        s = ORE.read_text(encoding="utf-8")
        block = s[s.index("local function seamHealthOf(q)"):s.index("local function fractionOf(s)")]
        self.assertIn('local rawPool = if type(E.oreHealth) == "table" then E.oreHealth[q] else nil', block)
        self.assertIn('local rawSeams = if type(E.qualitySeams) == "table" then E.qualitySeams[q] else nil', block)
        self.assertIn('local seams = math.max(1, seamsRaw)', block)
        self.assertIn('return pool / seams', block)
        self.assertNotIn('local pool = (E.oreHealth and E.oreHealth[q]) or 120', block)
