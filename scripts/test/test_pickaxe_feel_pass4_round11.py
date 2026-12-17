"""Pickaxe feel pass 4 round 11: later swings leave the shoulder with more urgency (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round11ReleaseUrgency(unittest.TestCase):
    def test_release_urgency_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RELEASE_URGENCY = { 1.0, 1.06, 1.14 }", c)
        fn = c[c.index("function PickaxeCarry.releaseUrgencyFor"):c.index("function PickaxeCarry.idleLift")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.RELEASE_URGENCY[n]", fn)
        self.assertIn("return math.clamp(value, 0.9, 1.25)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local urgency = PickaxeCarry.releaseUrgencyFor(rawStage)", step)
        self.assertIn("offExtra = offExtra * urgency", step)
        self.assertLess(fn.index("local offExtra = offStep / offBlend * 0.75") if "local offExtra = offStep / offBlend * 0.75" in fn else step.index("local offExtra = offStep / offBlend * 0.75"), step.index("offExtra = offExtra * urgency"))
        rows = [1.0, 1.06, 1.14]
        self.assertEqual(sorted(rows), rows)
if __name__ == "__main__":
    unittest.main()
