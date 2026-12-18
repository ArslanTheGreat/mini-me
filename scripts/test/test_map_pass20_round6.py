"""Map pass 20 round 6: OreNodes.dress must write a grade Pick default and sanitize Pick/Hits."""
from __future__ import annotations
import pathlib, unittest
ROOT = pathlib.Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src/server/OreNodes.luau"
MAP = ROOT / "projects/hidden-gems/Server/OreNodes.luau"
class MapPass20Round6(unittest.TestCase):
    def test_pick_and_hits_sanitized(self) -> None:
        for path in (BETA, MAP):
            s = path.read_text(encoding="utf-8")
            self.assertIn("local function validCount(value: number?, fallback: number): number", s)
            dress = s[s.index("function OreNodes.dress("):s.index("-- Adopt every map folder")]
            self.assertIn('if node:GetAttribute("Pick") == nil then', dress)
            self.assertIn('node:SetAttribute("Pick", math.max(1, math.floor(need)))', dress)
            self.assertIn('local safePick = validCount(node:GetAttribute("Pick"), 1)', dress)
            self.assertIn('if safePick ~= node:GetAttribute("Pick") then', dress)
            self.assertIn('local safeHits = validCount(node:GetAttribute("Hits"), validCount(Config.seamHits, 1))', dress)
            self.assertIn('if safeHits ~= node:GetAttribute("Hits") then', dress)
        self.assertEqual(BETA.read_text(encoding="utf-8"), MAP.read_text(encoding="utf-8"))
