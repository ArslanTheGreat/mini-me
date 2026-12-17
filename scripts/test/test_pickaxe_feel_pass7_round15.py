"""Pickaxe feel pass 7 round 15: hit streak heats the spark mix (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round15StreakSparkHeat(unittest.TestCase):
    def test_streak_heat_helper_and_spark_mix(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakHeat(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakHeat"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.25, 1.0, 1.25)", fn)
        jc = code(JCLIENT)
        sp = jc[jc.index("local function sparks"):jc.index("local function impactFrameFlash")]
        old = "hotMix = math.clamp(hotMix + streak, 0, 0.95)"
        new = "hotMix = math.clamp(hotMix * Juice.hitStreakHeat(streak), 0, 0.95)"
        self.assertIn(old, sp)
        self.assertIn(new, sp)
        self.assertLess(sp.index(old), sp.index(new))
        self.assertLess(sp.index(new), sp.index("up = math.clamp(up * Juice.hitStreakSparkUp(streak), 0.5, 1.6)"))
if __name__ == "__main__":
    unittest.main()
