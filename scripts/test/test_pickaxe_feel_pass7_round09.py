"""Pickaxe feel pass 7 round 9: swing stage drop depth differs by stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round09DropDepthStage(unittest.TestCase):
    def test_drop_depth_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.DROP_DEPTH_STAGE = { 1.0, 0.88, 1.18 }", c)
        fn = c[c.index("function PickaxeCarry.dropDepthFor"):c.index("function PickaxeCarry.swingDropFor")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.DROP_DEPTH_STAGE[n]", fn)
        self.assertIn("return math.clamp(value, 0.75, 1.25)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local stageDepth = PickaxeCarry.dropDepthFor(rawStage)", step)
        self.assertIn("dropTarget = dropTarget * stageDepth", step)
        self.assertLess(step.index("local dropTarget = if target == 0 then PickaxeCarry.swingDropFor(rawStage) else 0"),
                        step.index("dropTarget = dropTarget * stageDepth"))
        self.assertLess(step.index("dropTarget = dropTarget * stageDepth"), step.index("local dropBlend = tonumber(PickaxeCarry.DROP_BLEND) or 0.10"))
if __name__ == "__main__":
    unittest.main()
