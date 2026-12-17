"""Pickaxe feel pass 8 round 17: hit streak thickens the impact bar (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round17StreakBarHeight(unittest.TestCase):
    def test_streak_bar_height_helper_and_bar_height(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakBarHeight(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakBarHeight"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.2, 1.0, 1.2)", fn)
        jc = code(JCLIENT)
        imp = jc[jc.index("local function impactFrameFlash"):jc.index("local function shake")]
        old = "local barHeight = math.clamp(finiteNumber(CONFIG.impactBarHeight, 0.012), 0.004, 0.05)"
        new = "barHeight = barHeight * Juice.hitStreakBarHeight(state.hitHeat)"
        self.assertIn(old, imp)
        self.assertIn(new, imp)
        self.assertLess(imp.index(old), imp.index(new))
        self.assertLess(imp.index(new), imp.index("local barSeconds = Juice.linger(\"impactBarSeconds\", 0.14) * frameHold"))
if __name__ == "__main__":
    unittest.main()
