"""Pickaxe feel pass 6 round 9: swing drop blend differs by stage (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round09DropBlendStage(unittest.TestCase):
    def test_drop_blend_per_stage(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.DROP_BLEND_STAGE = { 1.0, 0.85, 1.15 }", c)
        fn = c[c.index("function PickaxeCarry.dropBlendFor"):c.index("function PickaxeCarry.idleLift")]
        self.assertIn("n = math.clamp(math.floor(n), 1, 3)", fn)
        self.assertIn("value = PickaxeCarry.DROP_BLEND_STAGE[n]", fn)
        self.assertIn("return math.clamp(value, 0.7, 1.3)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local stageDrop = PickaxeCarry.dropBlendFor(rawStage)", step)
        self.assertIn("dropBlend = dropBlend * stageDrop", step)
        rows = [1.0, 0.85, 1.15]
        self.assertLess(rows[1], rows[0])
        self.assertGreater(rows[2], rows[0])
if __name__ == "__main__":
    unittest.main()
