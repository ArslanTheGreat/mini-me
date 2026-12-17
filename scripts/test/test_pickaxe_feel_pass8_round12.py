"""Pickaxe feel pass 8 round 12: backpedaling shortens the return hold further (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round12ReturnHoldBackCut(unittest.TestCase):
    def test_return_hold_shortens_with_backpedal(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RETURN_HOLD_BACK_CUT = 0.25", c)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        for s in ("local holdBack = if isFiniteNumber(st.back) then math.clamp(st.back, 0, 1) else 0",
                  "local holdBackCut = tonumber(PickaxeCarry.RETURN_HOLD_BACK_CUT) or 0.25",
                  "local holdBackMove = math.clamp(1 - holdBack * holdBackCut, 0.5, 1)",
                  "hold = hold * holdBackMove"):
            self.assertIn(s, step)
        self.assertLess(step.index("hold = hold * holdStrafeMove"), step.index("hold = hold * holdBackMove"))
        self.assertLess(step.index("hold = hold * holdBackMove"), step.index("if st.returnHold < hold then"))
if __name__ == "__main__":
    unittest.main()
