"""Pickaxe feel pass 8 round 14: hit streak scales the impact frame flash (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round14StreakImpactScale(unittest.TestCase):
    def test_streak_scale_helper_and_impact_scale(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakScale(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakScale"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.1, 1.0, 1.1)", fn)
        jc = code(JCLIENT)
        imp = jc[jc.index("local function impactFrameFlash"):jc.index("local function shake")]
        old = "scale = math.clamp(scale * (1 + streak * 0.6), 0.75, 1.6)"
        new = "scale = math.clamp(scale * Juice.hitStreakScale(state.hitHeat), 0.75, 1.6)"
        self.assertIn(old, imp)
        self.assertIn(new, imp)
        self.assertLess(imp.index(old), imp.index(new))
        self.assertLess(imp.index(new), imp.index("state.impactToken += 1"))
if __name__ == "__main__":
    unittest.main()
