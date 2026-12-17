"""Pickaxe feel pass 7 round 17: hit streak extends the impact bar hold (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round17StreakBarHold(unittest.TestCase):
    def test_streak_bar_hold_helper_and_bar_seconds(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakBarHold(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakBarHold"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.25, 1.0, 1.25)", fn)
        jc = code(JCLIENT)
        imp = jc[jc.index("local function impactFrameFlash"):jc.index("local function shake")]
        old = "local barSeconds = Juice.linger(\"impactBarSeconds\", 0.14) * frameHold"
        new = "barSeconds = barSeconds * Juice.hitStreakBarHold(state.hitHeat)"
        self.assertIn(old, imp)
        self.assertIn(new, imp)
        self.assertLess(imp.index(old), imp.index(new))
        self.assertLess(imp.index(new), imp.index("impactBar.Position = UDim2.fromScale(0.5, 0.5)"))
if __name__ == "__main__":
    unittest.main()
