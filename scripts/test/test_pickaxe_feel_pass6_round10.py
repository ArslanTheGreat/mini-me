"""Pickaxe feel pass 6 round 10: stage lean blend differs by swing stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round10LeanBlendStage(unittest.TestCase):
    def test_lean_blend_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.LEAN_BLEND_STAGE = { 1.0, 1.15, 0.9 }", c)
        fn = c[c.index("function PickaxeCarry.leanBlendFor"):c.index("function PickaxeCarry.idleLift")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.LEAN_BLEND_STAGE[n]", fn)
        self.assertIn("return math.clamp(value, 0.75, 1.3)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local stageLean = PickaxeCarry.leanBlendFor(rawStage)", step)
        self.assertIn("leanBlend = leanBlend * stageLean", step)
        self.assertLess(step.index("leanBlend = leanBlend * stageLean"), step.index("st.swingLean = smoothValue(st.swingLean, leanTarget, stepClamped, leanBlend)"))
if __name__ == "__main__":
    unittest.main()
