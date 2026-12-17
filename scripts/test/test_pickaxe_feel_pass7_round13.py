"""Pickaxe feel pass 7 round 13: hit streak heats the slash hot mix (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round13StreakSlashHeat(unittest.TestCase):
    def test_streak_slash_helper_and_hot_mix(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakSlash(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakSlash"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.15, 1.0, 1.15)", fn)
        jc = code(JCLIENT)
        sl = jc[jc.index("local function slash"):jc.index("local function sparks")]
        old = "hotMix = math.clamp(hotMix * Juice.hitStreakHot(state.hitHeat), 0, 0.95)"
        new = "hotMix = math.clamp(hotMix * Juice.hitStreakSlash(state.hitHeat), 0, 0.95)"
        self.assertIn(old, sl)
        self.assertIn(new, sl)
        self.assertLess(sl.index(old), sl.index(new))
        self.assertLess(sl.index(new), sl.index("state.nextSlash = state.nextSlash % #made.slash + 1"))
if __name__ == "__main__":
    unittest.main()
