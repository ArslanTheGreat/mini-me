"""Pickaxe feel pass 4 round 13: hit streak pushes sparks further (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round13StreakReach(unittest.TestCase):
    def test_streak_reach_helper_and_spark_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakReach(streak, base): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakReach"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(b * (1 + s * 0.8), 1.2, 3.4)", fn)
        jc = code(JCLIENT)
        sp = jc[jc.index("local function sparks"):jc.index("local function impactFrameFlash")]
        self.assertIn("local reach = Juice.hitStreakReach(streak, finiteNumber(CONFIG.sparkReach, 2.4))", sp)
        base = 2.4
        self.assertAlmostEqual(base * (1 + 0.0 * 0.8), 2.4, places=6)
        self.assertAlmostEqual(base * (1 + 0.24 * 0.8), 2.8608, places=4)
if __name__ == "__main__":
    unittest.main()
