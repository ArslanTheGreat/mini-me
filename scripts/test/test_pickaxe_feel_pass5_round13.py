"""Pickaxe feel pass 5 round 13: hit streak tightens the spark burst stagger (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round13StreakStagger(unittest.TestCase):
    def test_streak_stagger_helper_and_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakStagger(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakStagger"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 - s * 1.5, 0.6, 1.0)", fn)
        jc = code(JCLIENT)
        sp = jc[jc.index("local function sparks"):jc.index("local function impactFrameFlash")]
        self.assertIn("local stagger = math.clamp(finiteNumber(CONFIG.sparkStagger, 0.012), 0, 0.04) * Juice.hitStreakStagger(streak)", sp)
        self.assertAlmostEqual(1 - 0.24 * 1.5, 0.64, places=4)
if __name__ == "__main__":
    unittest.main()
