"""Pickaxe feel pass 4 round 16: hit streak lingers the slash afterglow (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round16StreakAfterglow(unittest.TestCase):
    def test_streak_afterglow_helper_and_slash_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakAfterglow(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakAfterglow"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + s * 0.5, 1.0, 1.14)", fn)
        jc = code(JCLIENT)
        sl = jc[jc.index("local function slash"):jc.index("local function sparks")]
        self.assertIn("seconds = seconds * afterglow", sl)
        self.assertIn("seconds = seconds * Juice.hitStreakAfterglow(state.hitHeat)", sl)
        self.assertLess(sl.index("seconds = seconds * afterglow"), sl.index("seconds = seconds * Juice.hitStreakAfterglow(state.hitHeat)"))
        self.assertAlmostEqual(1 + 0.24 * 0.5, 1.12, places=4)
if __name__ == "__main__":
    unittest.main()
