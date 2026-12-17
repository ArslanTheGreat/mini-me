"""Pickaxe feel pass 6 round 17: hit streak sharpens the slash tail (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round17StreakTail(unittest.TestCase):
    def test_streak_tail_helper_and_slash_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakTail(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakTail"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 - (s / 0.24) * 0.15, 0.85, 1.0)", fn)
        jc = code(JCLIENT)
        sl = jc[jc.index("local function slash"):jc.index("local function sparks")]
        self.assertIn("local tailAlpha = math.clamp(finiteNumber(CONFIG.slashTailAlpha, 0.38), 0.08, 0.9)", sl)
        self.assertIn("tailAlpha = tailAlpha * Juice.hitStreakTail(state.hitHeat)", sl)
        self.assertLess(sl.index("local tailAlpha = math.clamp"), sl.index("tailAlpha = tailAlpha * Juice.hitStreakTail(state.hitHeat)"))
        self.assertLess(sl.index("tailAlpha = tailAlpha * Juice.hitStreakTail(state.hitHeat)"), sl.index("arc.Transparency = math.min(1, arc.Transparency + (tailAlpha - arc.Transparency) * (1 - t))"))
if __name__ == "__main__":
    unittest.main()
