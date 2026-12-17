"""Pickaxe feel pass 3 round 16: sparks leave in a staggered burst (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
JUICE = ROOT / "projects/hidden-gems-beta/src/shared/PickaxeJuice.luau"
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round16SparkStagger(unittest.TestCase):
    def test_sparks_stagger_launch(self):
        j = code(JUICE)
        self.assertIn("sparkStagger = 0.012,", j)
        c = code(CLIENT)
        sp = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        self.assertIn("local stagger = math.clamp(finiteNumber(CONFIG.sparkStagger, 0.012), 0, 0.04) * Juice.hitStreakStagger(streak)", sp)
        self.assertIn("local delay = (i - 1) * stagger", sp)
        self.assertIn("local function launch()", sp)
        self.assertIn("if slot.token ~= token or not spark or not spark.Parent then", sp)
        self.assertIn("task.delay(delay, launch)", sp)
        self.assertLess(sp.index("local delay = (i - 1) * stagger"), sp.index("task.delay(delay, launch)"))
if __name__ == "__main__":
    unittest.main()
