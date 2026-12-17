"""Pickaxe feel pass 8 round 9: swing stage drop return timing differs by stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round09DropReturnStage(unittest.TestCase):
    def test_drop_return_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.DROP_RETURN_STAGE = { 1.0, 0.9, 1.1 }", c)
        fn = c[c.index("function PickaxeCarry.dropReturnFor"):c.index("function PickaxeCarry.swingDropFor")]
        self.assertIn("value = PickaxeCarry.DROP_RETURN_STAGE[n]", fn)
        self.assertIn("return math.clamp(value, 0.8, 1.2)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        for s in ("local stageDropReturn = PickaxeCarry.dropReturnFor(rawStage)", "if target ~= 0 then", "dropBlend = dropBlend * stageDropReturn"):
            self.assertIn(s, step)
        self.assertLess(step.index("dropBlend = dropBlend * stageDrop"), step.index("local stageDropReturn = PickaxeCarry.dropReturnFor(rawStage)"))
        self.assertLess(step.index("dropBlend = dropBlend * stageDropReturn"), step.index("st.drop = smoothValue(st.drop, dropTarget, step, dropBlend)"))
if __name__ == "__main__":
    unittest.main()
