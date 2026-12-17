"""Pickaxe feel pass 8 round 13: hit streak raises the slash core heat (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round13StreakSlashCore(unittest.TestCase):
    def test_streak_core_helper_and_slash_core(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakCore(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakCore"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.12, 1.0, 1.12)", fn)
        jc = code(JCLIENT)
        sl = jc[jc.index("local function slash"):jc.index("local function sparks")]
        old = "local core = math.clamp(finiteNumber(swing and swing.core, 0.45), 0, 0.95)"
        new = "core = math.clamp(core * Juice.hitStreakCore(state.hitHeat), 0, 0.95)"
        self.assertIn(old, sl)
        self.assertIn(new, sl)
        self.assertLess(sl.index(old), sl.index(new))
        self.assertLess(sl.index(new), sl.index("local hotColour = Juice.hitHot(stage)"))
if __name__ == "__main__":
    unittest.main()
