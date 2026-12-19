"""Pickaxe feel pass 83 round 06: Carry step latches phone layout through an active swing and recomputes when idle (TEST ONLY)."""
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
class PickaxeFeelPass83Round06Test(unittest.TestCase):
    def test_round_06_carry_latch(self):
        c = code(CARRY)
        s = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("local phaseNow = character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR)", s)
        self.assertIn("if phaseNow == PickaxeCarry.COMBO_ACTIVE and type(st.phone) == \"boolean\" then", s)
        self.assertIn("st.phone = st.phone == true", s)
        self.assertIn("st.phone = phoneNow()", s)
        self.assertLess(s.index("local phaseNow = character:GetAttribute(PickaxeCarry.COMBO_PHASE_ATTR)"), s.index("st.phone = phoneNow()"))
        self.assertLess(s.index("st.phone = phoneNow()"), s.index("local joint = resolve(st)"))
        # Rotate mid-swing: the flag holds; after idle the new viewport is read.
        state = {"phone": True}
        def step(phase, viewport_phone):
            if phase == "active" and isinstance(state["phone"], bool):
                state["phone"] = state["phone"] is True
            else:
                state["phone"] = viewport_phone
            return state["phone"]
        self.assertTrue(step("active", False))
        self.assertTrue(step("active", False))
        self.assertFalse(step("idle", False))
        self.assertFalse(step("active", True))
        self.assertTrue(step("idle", True))
        parity(self)
if __name__ == "__main__":
    unittest.main()
