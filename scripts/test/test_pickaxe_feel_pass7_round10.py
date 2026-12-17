"""Pickaxe feel pass 7 round 10: swing stage lean depth differs by stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round10LeanDepthStage(unittest.TestCase):
    def test_lean_depth_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LEAN_DEPTH_STAGE = { 1.0, 1.1, 0.9 }", c)
        fn = c[c.index("function PickaxeCarry.leanDepthFor"):c.index("function PickaxeCarry.swingLiftFor")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.LEAN_DEPTH_STAGE[n]", fn)
        self.assertIn("return math.clamp(value, 0.75, 1.25)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local leanDepth = PickaxeCarry.leanDepthFor(rawStage)", step)
        self.assertIn("leanTarget = leanTarget * leanDepth", step)
        self.assertLess(step.index("local leanTarget = if target == 0 then PickaxeCarry.swingLeanFor(rawStage) else 0"),
                        step.index("leanTarget = leanTarget * leanDepth"))
        self.assertLess(step.index("leanTarget = leanTarget * leanDepth"), step.index("local stageLean = PickaxeCarry.leanBlendFor(rawStage)"))
if __name__ == "__main__":
    unittest.main()
