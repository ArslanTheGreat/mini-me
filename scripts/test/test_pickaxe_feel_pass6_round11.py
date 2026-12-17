"""Pickaxe feel pass 6 round 11: stage swing lift blend differs by swing stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round11LiftBlendStage(unittest.TestCase):
    def test_lift_blend_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.SWING_LIFT_STAGE = { 1.0, 0.9, 1.15 }", c)
        fn = c[c.index("function PickaxeCarry.swingLiftBlendFor"):c.index("function PickaxeCarry.idleLift")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.SWING_LIFT_STAGE[n]", fn)
        self.assertIn("return math.clamp(value, 0.75, 1.3)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local stageLift = PickaxeCarry.swingLiftBlendFor(rawStage)", step)
        self.assertIn("liftBlend = liftBlend * stageLift", step)
        self.assertLess(step.index("liftBlend = liftBlend * stageLift"), step.index("st.swingLift = smoothValue(st.swingLift, liftTarget, stepClamped, liftBlend)"))
if __name__ == "__main__":
    unittest.main()
