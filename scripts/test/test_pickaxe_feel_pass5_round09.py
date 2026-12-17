"""Pickaxe feel pass 5 round 9: return to shoulder blend differs by swing stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round09ReturnBlendStage(unittest.TestCase):
    def test_return_blend_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RETURN_BLEND_STAGE = { 1.0, 0.92, 1.12 }", c)
        fn = c[c.index("function PickaxeCarry.returnBlendFor"):c.index("function PickaxeCarry.idleLift")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.RETURN_BLEND_STAGE[n]", fn)
        self.assertIn("return math.clamp(value, 0.85, 1.25)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local stageReturn = PickaxeCarry.returnBlendFor(rawStage)", step)
        self.assertIn("local soften = math.clamp(blend / (returnBlend * stageReturn), 0.5, 1)", step)
        rows = [1.0, 0.92, 1.12]
        self.assertLess(rows[1], rows[0])
        self.assertGreater(rows[2], rows[0])
if __name__ == "__main__":
    unittest.main()
