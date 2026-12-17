"""Pickaxe feel pass 6 round 16: hit streak extends the impact frame hold (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round16StreakHold(unittest.TestCase):
    def test_streak_hold_helper_and_impact_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakHold(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakHold"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.12, 1.0, 1.12)", fn)
        jc = code(JCLIENT)
        imp = jc[jc.index("local function impactFrameFlash"):jc.index("local function shake")]
        self.assertIn("seconds = seconds * frameHold", imp)
        self.assertIn("seconds = seconds * Juice.hitStreakHold(state.hitHeat)", imp)
        self.assertLess(imp.index("seconds = seconds * frameHold"), imp.index("seconds = seconds * Juice.hitStreakHold(state.hitHeat)"))
        self.assertLess(imp.index("seconds = seconds * Juice.hitStreakHold(state.hitHeat)"), imp.index("impactFrame.Visible = true"))
if __name__ == "__main__":
    unittest.main()
