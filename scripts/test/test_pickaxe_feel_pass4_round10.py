"""Pickaxe feel pass 4 round 10: carry blend uses a smoother weight curve (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round10EaseWeight(unittest.TestCase):
    def test_smoother_weight_curve(self):
        c = code(CARRY)
        fn = c[c.index("function PickaxeCarry.easeWeight"):c.index("function PickaxeCarry.idleLift")]
        self.assertIn("local w = tonumber(weight) or 0", fn)
        self.assertIn("w = math.clamp(w, 0, 1)", fn)
        self.assertIn("return w * w * w * (w * (w * 6 - 15) + 10)", fn)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local eased = PickaxeCarry.easeWeight(weight)", step)
        self.assertNotIn("local eased = weight * weight * (3 - 2 * weight)", step)
        for w in (0.0, 0.25, 0.5, 0.75, 1.0):
            curved = w * w * w * (w * (w * 6 - 15) + 10)
            self.assertGreaterEqual(curved, 0.0)
            self.assertLessEqual(curved, 1.0)
if __name__ == "__main__":
    unittest.main()
