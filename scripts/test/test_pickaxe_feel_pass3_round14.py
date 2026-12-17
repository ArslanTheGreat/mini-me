"""Pickaxe feel pass 3 round 14: spark core heat follows the stage row (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round14SparkCore(unittest.TestCase):
    def test_stage_core_bias_in_sparks(self):
        c = code(CLIENT)
        sp = c[c.index("local function sparks"):c.index("local function impactFrameFlash")]
        self.assertIn("local swing = Juice.swingFeel(stage)", sp)
        self.assertIn("local core = math.clamp(finiteNumber(swing and swing.core, 0.55), 0, 0.95)", sp)
        self.assertIn("hotMix = math.clamp(hotMix + (core - 0.55), 0, 0.95)", sp)
        self.assertLess(sp.index("local core = math.clamp(finiteNumber(swing and swing.core, 0.55), 0, 0.95)"), sp.index("for i = 1, count do"))
        self.assertLess(sp.index("hotMix = math.clamp(hotMix + (core - 0.55), 0, 0.95)"), sp.index("for i = 1, count do"))
if __name__ == "__main__":
    unittest.main()
