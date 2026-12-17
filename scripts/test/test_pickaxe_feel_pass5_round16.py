"""Pickaxe feel pass 5 round 16: hit streak lifts spark spray upward (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round16StreakSparkUp(unittest.TestCase):
    def test_streak_spark_up_helper_and_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakSparkUp(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakSparkUp"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.3, 1.0, 1.3)", fn)
        jc = code(JCLIENT)
        sp = jc[jc.index("local function sparks"):jc.index("local function impactFrameFlash")]
        self.assertIn("local up = math.clamp(finiteNumber(feel and feel.sparkUp, 1), 0.5, 1.5)", sp)
        self.assertIn("up = math.clamp(up * Juice.hitStreakSparkUp(streak), 0.5, 1.6)", sp)
        self.assertLess(sp.index("local up = math.clamp(finiteNumber(feel and feel.sparkUp, 1), 0.5, 1.5)"), sp.index("up = math.clamp(up * Juice.hitStreakSparkUp(streak), 0.5, 1.6)"))
if __name__ == "__main__":
    unittest.main()
