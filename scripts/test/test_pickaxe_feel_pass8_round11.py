"""Pickaxe feel pass 8 round 11: swing stage lift return timing differs by stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round11LiftReturnStage(unittest.TestCase):
    def test_lift_return_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LIFT_RETURN_STAGE = { 1.0, 1.1, 0.9 }", c)
        fn = c[c.index("function PickaxeCarry.liftReturnFor"):c.index("function PickaxeCarry.easeWeight")]
        self.assertIn("value = PickaxeCarry.LIFT_RETURN_STAGE[n]", fn)
        self.assertIn("return math.clamp(value, 0.8, 1.2)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        for s in ("local stageLiftReturn = PickaxeCarry.liftReturnFor(rawStage)", "liftBlend = liftBlend * stageLiftReturn"):
            self.assertIn(s, step)
        self.assertLess(step.index("liftBlend = liftBlend * stageLift"), step.index("local stageLiftReturn = PickaxeCarry.liftReturnFor(rawStage)"))
        self.assertLess(step.index("liftBlend = liftBlend * stageLiftReturn"), step.index("st.swingLift = smoothValue(st.swingLift, liftTarget, stepClamped, liftBlend)"))
if __name__ == "__main__":
    unittest.main()
