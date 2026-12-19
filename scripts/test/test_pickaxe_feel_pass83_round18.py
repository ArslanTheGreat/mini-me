"""Pickaxe feel pass 83 round 18: carry and juice agree on the phone flag mid-swing when the viewport changes (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass83Round18Test(unittest.TestCase):
    def test_round_18_agreement_mid_swing(self):
        cc = code(CARRY)
        cj = code(CLIENT)
        s = fn(cc, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("if phaseNow == PickaxeCarry.COMBO_ACTIVE and type(st.phone) == \"boolean\" then", s)
        self.assertIn("st.phone = st.phone == true", s)
        jh = fn(cj, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        self.assertIn('local shared = character:GetAttribute("HG_PickCarryPhone")', jh)
        self.assertIn('if type(shared) == "boolean" then', jh)
        self.assertIn("return shared", jh)
        # Mid-swing rotate: Carry keeps true, Juice reads true from the shared attr even though the local viewport is desktop.
        carry_phone = True
        attr = None
        def carry_step(phase, local_phone):
            nonlocal carry_phone, attr
            if phase == "active" and isinstance(carry_phone, bool):
                carry_phone = carry_phone is True
            else:
                carry_phone = local_phone
            attr = carry_phone is True
            return attr
        def juice_phone(local_phone):
            if isinstance(attr, bool):
                return attr
            return local_phone
        self.assertTrue(carry_step("active", False))
        self.assertTrue(juice_phone(False))
        self.assertTrue(carry_step("active", False))
        self.assertTrue(juice_phone(False))
        self.assertFalse(carry_step("idle", False))
        self.assertFalse(juice_phone(False))
        parity(self)
if __name__ == "__main__":
    unittest.main()
