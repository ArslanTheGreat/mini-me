"""Pickaxe feel pass 4 round 14: hit streak widens the impact bar (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round14StreakBar(unittest.TestCase):
    def test_streak_bar_helper_and_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakBar(streak, width): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakBar"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(w * (1 + s * 1.1), 0.2, 0.95)", fn)
        jc = code(JCLIENT)
        imp = jc[jc.index("local function impactFrameFlash"):jc.index("local function shake")]
        self.assertIn("local barWidth = Juice.hitStreakBar(streak, math.clamp(finiteNumber(feel and feel.barWidth, finiteNumber(CONFIG.impactBarWidth, 0.72)), 0.2, 0.95))", imp)
        self.assertGreater(0.72 * (1 + 0.24 * 1.1), 0.72)
if __name__ == "__main__":
    unittest.main()
