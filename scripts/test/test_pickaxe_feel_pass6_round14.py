"""Pickaxe feel pass 6 round 14: hit streak warms the impact bar (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round14StreakTint(unittest.TestCase):
    def test_streak_tint_helper_and_bar_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakTint(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakTint"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(0.5 + (s / 0.24) * 0.2, 0.5, 0.7)", fn)
        jc = code(JCLIENT)
        imp = jc[jc.index("local function impactFrameFlash"):jc.index("local function shake")]
        self.assertIn("impactBar.BackgroundColor3 = barColour:Lerp(hot, Juice.hitStreakTint(state.hitHeat))", imp)
if __name__ == "__main__":
    unittest.main()
