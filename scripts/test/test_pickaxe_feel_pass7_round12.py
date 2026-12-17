"""Pickaxe feel pass 7 round 12: strafing shortens the return hold further (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round12ReturnHoldStrafeCut(unittest.TestCase):
    def test_return_hold_shortens_with_strafe(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RETURN_HOLD_STRAFE_CUT = 0.2", c)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        for s in ("local holdStrafe = if isFiniteNumber(st.strafe) then math.abs(st.strafe) else 0",
                  "local holdStrafeCut = tonumber(PickaxeCarry.RETURN_HOLD_STRAFE_CUT) or 0.2",
                  "local holdStrafeMove = math.clamp(1 - holdStrafe * holdStrafeCut, 0.5, 1)",
                  "hold = hold * holdStrafeMove"):
            self.assertIn(s, step)
        self.assertLess(step.index("hold = hold * holdMove"), step.index("hold = hold * holdStrafeMove"))
        self.assertLess(step.index("hold = hold * holdStrafeMove"), step.index("if st.returnHold < hold then"))
if __name__ == "__main__":
    unittest.main()
