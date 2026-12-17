"""Pickaxe feel pass 7 round 11: swing stage lift depth differs by stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round11LiftDepthStage(unittest.TestCase):
    def test_lift_depth_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LIFT_DEPTH_STAGE = { 1.0, 0.92, 1.12 }", c)
        fn = c[c.index("function PickaxeCarry.liftDepthFor"):c.index("function PickaxeCarry.easeWeight")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.LIFT_DEPTH_STAGE[n]", fn)
        self.assertIn("return math.clamp(value, 0.75, 1.25)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local liftDepth = PickaxeCarry.liftDepthFor(rawStage)", step)
        self.assertIn("liftTarget = liftTarget * liftDepth", step)
        self.assertLess(step.index("local liftTarget = if target == 0 then PickaxeCarry.swingLiftFor(rawStage) else 0"),
                        step.index("liftTarget = liftTarget * liftDepth"))
        self.assertLess(step.index("liftTarget = liftTarget * liftDepth"), step.index("local stageLift = PickaxeCarry.swingLiftBlendFor(rawStage)"))
if __name__ == "__main__":
    unittest.main()
