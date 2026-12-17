"""Pickaxe feel pass 8 round 10: swing stage lean return timing differs by stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round10LeanReturnStage(unittest.TestCase):
    def test_lean_return_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LEAN_RETURN_STAGE = { 1.0, 0.9, 1.1 }", c)
        fn = c[c.index("function PickaxeCarry.leanReturnFor"):c.index("function PickaxeCarry.swingLiftFor")]
        self.assertIn("value = PickaxeCarry.LEAN_RETURN_STAGE[n]", fn)
        self.assertIn("return math.clamp(value, 0.8, 1.2)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        for s in ("local stageLeanReturn = PickaxeCarry.leanReturnFor(rawStage)", "leanBlend = leanBlend * stageLeanReturn"):
            self.assertIn(s, step)
        self.assertLess(step.index("leanBlend = leanBlend * stageLean"), step.index("local stageLeanReturn = PickaxeCarry.leanReturnFor(rawStage)"))
        self.assertLess(step.index("leanBlend = leanBlend * stageLeanReturn"), step.index("st.swingLean = smoothValue(st.swingLean, leanTarget, stepClamped, leanBlend)"))
if __name__ == "__main__":
    unittest.main()
