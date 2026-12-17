"""Pickaxe feel pass 4 round 9: return hold varies by swing stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round09ReturnHoldStage(unittest.TestCase):
    def test_return_hold_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RETURN_HOLD_STAGE = { 0.04, 0.03, 0.055 }", c)
        fn = c[c.index("function PickaxeCarry.returnHoldFor"):c.index("function PickaxeCarry.idleLift")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.RETURN_HOLD_STAGE[n]", fn)
        self.assertIn("return math.clamp(value, 0.01, 0.12)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local hold = PickaxeCarry.returnHoldFor(rawStage)", step)
        self.assertNotIn("local hold = tonumber(PickaxeCarry.RETURN_HOLD_SECONDS)", step)
        rows = [0.04, 0.03, 0.055]
        self.assertLess(rows[1], rows[0])
        self.assertGreater(rows[2], rows[0])
if __name__ == "__main__":
    unittest.main()
