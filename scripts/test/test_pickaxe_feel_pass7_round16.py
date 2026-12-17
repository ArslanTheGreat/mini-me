"""Pickaxe feel pass 7 round 16: hit streak tightens the slash segment stagger (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round16StreakSlashStagger(unittest.TestCase):
    def test_streak_slash_stagger_helper_and_delay(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakSlashStagger(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakSlashStagger"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 - (s / 0.24) * 0.2, 0.8, 1.0)", fn)
        jc = code(JCLIENT)
        sl = jc[jc.index("local function slash"):jc.index("local function sparks")]
        old = "local delay = order * stagger"
        new = "delay = delay * Juice.hitStreakSlashStagger(state.hitHeat)"
        self.assertIn(old, sl)
        self.assertIn(new, sl)
        self.assertLess(sl.index(old), sl.index(new))
        self.assertLess(sl.index(new), sl.index("local function startFade()"))
if __name__ == "__main__":
    unittest.main()
