"""Pickaxe feel pass 6 round 12: moving shortens the return hold (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round12ReturnHoldMoveCut(unittest.TestCase):
    def test_return_hold_shortens_with_motion(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RETURN_HOLD_MOVE_CUT = 0.35", c)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        for s in ("local holdCut = tonumber(PickaxeCarry.RETURN_HOLD_MOVE_CUT) or 0.35",
                  "local holdPace = if isFiniteNumber(st.pace) then st.pace else 0",
                  "local holdRun = if isFiniteNumber(st.run) then st.run else 0",
                  "local holdMove = math.clamp(1 - (holdPace + holdRun) * holdCut, 0.3, 1)",
                  "hold = hold * holdMove"):
            self.assertIn(s, step)
        self.assertLess(step.index("local hold = PickaxeCarry.returnHoldFor(rawStage)"), step.index("hold = hold * holdMove"))
if __name__ == "__main__":
    unittest.main()
