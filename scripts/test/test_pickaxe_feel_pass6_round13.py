"""Pickaxe feel pass 6 round 13: hit streak widens the slash span (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round13StreakSpan(unittest.TestCase):
    def test_streak_span_helper_and_slash_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakSpan(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakSpan"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.08, 1.0, 1.08)", fn)
        jc = code(JCLIENT)
        sl = jc[jc.index("local function slash"):jc.index("local function sparks")]
        self.assertIn("span = span * feel.spanScale", sl)
        self.assertIn("span = span * Juice.hitStreakSpan(state.hitHeat)", sl)
        self.assertLess(sl.index("span = span * feel.spanScale"), sl.index("span = span * Juice.hitStreakSpan(state.hitHeat)"))
if __name__ == "__main__":
    unittest.main()
