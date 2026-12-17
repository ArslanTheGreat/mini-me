"""Pickaxe feel pass 5 round 14: hit streak brightens the impact frame flash (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round14StreakGlow(unittest.TestCase):
    def test_streak_glow_helper_and_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakGlow(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakGlow"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(s / 0.24, 0, 1)", fn)
        jc = code(JCLIENT)
        imp = jc[jc.index("local function impactFrameFlash"):jc.index("local function shake")]
        self.assertIn("impactFrame.BackgroundTransparency = 0.12 - Juice.hitStreakGlow(state.hitHeat) * 0.08", imp)
if __name__ == "__main__":
    unittest.main()
