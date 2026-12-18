"""Map pass 24 round 13: enduranceFactor multiplies raw Gemkin endurance config values and divides by a raw ref, so a bad config or tier reference errors a swing."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
M = ROOT / 'projects/hidden-gems/Server/Top/GemkinMine.luau'
class MapPass24Round13(unittest.TestCase):
    def test_endurance_config_guards(self) -> None:
        s = M.read_text(encoding="utf-8")
        block = s[s.index("local function enduranceFactor(s, ref, worked)"):s.index("-- One swing of the pick on one ore.")]
        self.assertIn('local fullSeconds = if type(G.enduranceFullSeconds) == "number" and G.enduranceFullSeconds == G.enduranceFullSeconds and G.enduranceFullSeconds ~= math.huge and G.enduranceFullSeconds >= 0 then G.enduranceFullSeconds else 12', block)
        self.assertIn('local fadeSeconds = if type(G.enduranceFadeSeconds) == "number" and G.enduranceFadeSeconds == G.enduranceFadeSeconds and G.enduranceFadeSeconds ~= math.huge and G.enduranceFadeSeconds > 0 then G.enduranceFadeSeconds else 10', block)
        self.assertIn('math.clamp(G.enduranceFloor, 0, 1)', block)
        self.assertIn('local speed = if type(ref) == "number" and ref == ref and ref ~= math.huge and ref > 0 then ref else 20', block)
        self.assertNotIn('G.enduranceFullSeconds * (1 + s.Endurance / ref)', block)
