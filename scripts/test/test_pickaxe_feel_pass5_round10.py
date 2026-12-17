"""Pickaxe feel pass 5 round 10: carry weight snaps cleanly to the shoulder (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round10WeightSnap(unittest.TestCase):
    def test_weight_snap_floor(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.WEIGHT_SNAP = 0.12", c)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local weightSnap = tonumber(PickaxeCarry.WEIGHT_SNAP) or 0.12", step)
        self.assertIn("if target == 1 and st.weight > 1 - weightSnap then", step)
        self.assertIn("st.weight = 1", step)
        self.assertLess(step.index("local weight = st.weight"), step.index("if target == 1 and st.weight > 1 - weightSnap then") + 1000)
if __name__ == "__main__":
    unittest.main()
