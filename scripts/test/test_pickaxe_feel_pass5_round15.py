"""Pickaxe feel pass 5 round 15: hit streak scales slash heat (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round15StreakHot(unittest.TestCase):
    def test_streak_hot_helper_and_slash_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakHot(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakHot"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.25, 1.0, 1.25)", fn)
        jc = code(JCLIENT)
        sl = jc[jc.index("local function slash"):jc.index("local function sparks")]
        self.assertIn("hotMix = math.clamp(hotMix + streak, 0, 0.95)", sl)
        self.assertIn("hotMix = math.clamp(hotMix * Juice.hitStreakHot(state.hitHeat), 0, 0.95)", sl)
        self.assertLess(sl.index("hotMix = math.clamp(hotMix + streak, 0, 0.95)"), sl.index("hotMix = math.clamp(hotMix * Juice.hitStreakHot(state.hitHeat), 0, 0.95)"))
if __name__ == "__main__":
    unittest.main()
