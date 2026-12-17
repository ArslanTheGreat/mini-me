"""Pickaxe feel pass 2 round 11: slash tapers and mixes a hot core colour (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round11SlashHot(unittest.TestCase):
    def test_taper_hot_core_and_finite_helper(self):
        j = code(JUICE)
        self.assertIn("slashTaper = 0.55,", j)
        self.assertIn("slashHotMix = 0.45,", j)
        c = code(CLIENT)
        self.assertIn("local function finiteNumber(value, fallback: number): number", c)
        self.assertIn("if not n or n ~= n or n == math.huge or n == -math.huge then", c)
        sl = c[c.index("local function slash"):c.index("local function sparks")]
        self.assertIn("local hotColour = Color3.fromRGB(255, 250, 236)", sl)
        self.assertIn("finiteNumber(CONFIG.slashHotMix, 0.45)", sl)
        self.assertIn("feel.hotMix", sl)
        self.assertIn("local taper = math.clamp(finiteNumber(CONFIG.slashTaper, 0.55), 0, 0.9)", sl)
        self.assertIn("local thin = thickness * (1 - taper * (1 - t))", sl)
        self.assertIn("arc.Size = Vector3.new(length", sl)
        self.assertIn("arc.Color = safeColour", sl)
        self.assertIn("arc.Color = safeColour:Lerp(hotColour, math.clamp(hotMix * segmentMix, 0, 0.95))", sl)
        self.assertIn("local segmentMix = 0.45 + 0.55 * math.abs(t - 0.5) * 2", sl)
if __name__ == "__main__":
    unittest.main()
