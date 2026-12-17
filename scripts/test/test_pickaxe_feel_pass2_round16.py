"""Pickaxe feel pass 2 round 16: sparks glow hot then cool and spin (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round16SparkLook(unittest.TestCase):
    def test_hot_colour_tween_and_spin(self):
        j = code(JUICE)
        self.assertIn("sparkHotMix = 0.55,", j)
        self.assertIn("sparkSpinDeg = 95,", j)
        c = code(CLIENT)
        sp = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        self.assertIn("local hotMix = math.clamp(finiteNumber(CONFIG.sparkHotMix, 0.55), 0, 0.95)", sp)
        self.assertIn("local spinDeg = math.clamp(finiteNumber(CONFIG.sparkSpinDeg, 95), 0, 180)", sp)
        self.assertIn("local hotColour = Juice.hitHot(stage)", sp)
        self.assertIn("spark.Color = safeColour", sp)
        self.assertIn("local heat = math.clamp(hotMix * (0.6 + 0.4 * (1 - i / count)), 0, 0.95)", sp)
        self.assertIn("spark.Color = safeColour:Lerp(hotColour, heat)", sp)
        self.assertIn("local reach = Juice.hitStreakReach(streak, finiteNumber(CONFIG.sparkReach, 2.4))", sp)
        self.assertIn("local endCF = CFrame.lookAt(endPos, endPos + dir) * CFrame.Angles(0, 0, math.rad(spinDeg * (if i % 2 == 0 then 1 else -1)))", sp)
        self.assertIn("CFrame = endCF,", sp)
        self.assertIn("Color = safeColour,", sp)
if __name__ == "__main__":
    unittest.main()
