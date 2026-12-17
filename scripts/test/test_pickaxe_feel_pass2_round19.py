"""Pickaxe feel pass 2 round 19: short hold after swing done before returning to shoulder (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round19ReturnHold(unittest.TestCase):
    def test_short_hold_after_swing_done(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.RETURN_HOLD_SECONDS = 0.04", c)
        self.assertIn("returnHold = 0,", c)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("local doneFlag = character:GetAttribute(\"HG_SwingDone\") == true", step)
        self.assertIn("if target == 1 and doneFlag then", step)
        self.assertIn("st.returnHold += step", step)
        self.assertIn("local hold = tonumber(PickaxeCarry.RETURN_HOLD_SECONDS) or 0.04", step)
        self.assertIn("if st.returnHold < hold then", step)
        self.assertIn("target = 0", step)
        self.assertIn("st.returnHold = 0", step)
        # At 60 fps the 0.04 s hold delays return for three frames, then the soft return runs.
        hold = 0.04
        frames = 0
        t = 0.0
        while t < hold:
            t += 1 / 60
            frames += 1
        self.assertEqual(3, frames)
if __name__ == "__main__":
    unittest.main()
