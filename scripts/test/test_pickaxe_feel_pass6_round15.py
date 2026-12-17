"""Pickaxe feel pass 6 round 15: hit streak grows the spark size (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
JCLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def text(p): return p.read_text(encoding="utf-8")
def code(p): return "\n".join(l.split("--",1)[0] for l in text(p).splitlines())
class Round15StreakSize(unittest.TestCase):
    def test_streak_size_helper_and_spark_use(self):
        j = code(JUICE)
        self.assertIn("function PickaxeJuice.hitStreakSize(streak): number", j)
        fn = j[j.index("function PickaxeJuice.hitStreakSize"):j.index("function PickaxeJuice.feelSummary")]
        self.assertIn("s = math.clamp(s, 0, 0.24)", fn)
        self.assertIn("return math.clamp(1 + (s / 0.24) * 0.18, 1.0, 1.18)", fn)
        jc = code(JCLIENT)
        sp = jc[jc.index("local function sparks"):jc.index("local function impactFrameFlash")]
        self.assertIn("local scale = 1 + sizeJitter * ((((i * 37) % 11) / 10) - 0.5)", sp)
        self.assertIn("scale = scale * Juice.hitStreakSize(streak)", sp)
        self.assertLess(sp.index("local scale = 1 + sizeJitter"), sp.index("scale = scale * Juice.hitStreakSize(streak)"))
if __name__ == "__main__":
    unittest.main()
