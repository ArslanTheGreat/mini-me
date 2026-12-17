"""Pickaxe feel pass 4 round 17: hit streak warms the impact frame (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round17StreakWarm(unittest.TestCase):
    def test_streak_warm_helper_and_impact_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakWarm(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakWarm"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(s * 1.6, 0, 0.42)", fn)
        jc = code(JCLIENT)
        imp = jc[jc.index("local function impactFrameFlash"):jc.index("local function shake")]
        self.assertIn("local warm = math.clamp((scale - 1) * 1.6 + finiteNumber(swing and swing.barWarm, 0) + Juice.hitStreakWarm(state.hitHeat), 0, 0.55)", imp)
        self.assertAlmostEqual(0.24 * 1.6, 0.384, places=4)
if __name__ == "__main__":
    unittest.main()
