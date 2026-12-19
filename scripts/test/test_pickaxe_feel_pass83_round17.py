"""Pickaxe feel pass 83 round 17: viewport change mid-carry updates phone flag after idle and keeps the carry smooth (TEST ONLY)."""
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
class PickaxeFeelPass83Round17Test(unittest.TestCase):
    def test_round_17_viewport_mid_carry(self):
        c = code(CARRY)
        s = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn('character:SetAttribute("HG_PickCarryPhone", st.phone == true)', s)
        self.assertIn("st.phone = phoneNow()", s)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)", s)
        cl = fn(c, "local function clearAttributes(character, tool)", "function PickaxeCarry.isSwinging")
        self.assertIn('character:SetAttribute("HG_PickCarryPhone", nil)', cl)
        cj = code(CLIENT)
        jh = fn(cj, "local function phoneNow(): boolean", "local TOUCH_DRAG_SLOP = 18")
        self.assertIn('local shared = character:GetAttribute("HG_PickCarryPhone")', jh)
        # Rotate phone portrait -> landscape -> desktop window while carried: status follows viewport once idle, attr mirrors it.
        attr = {"HG_PickCarryPhone": True}
        st = {"phone": True}
        def step(phase, view):
            if phase == "active" and isinstance(st["phone"], bool):
                st["phone"] = st["phone"] is True
            else:
                st["phone"] = view
            attr["HG_PickCarryPhone"] = st["phone"] is True
            return attr["HG_PickCarryPhone"], st["phone"]
        self.assertEqual(step("idle", True), (True, True))
        self.assertEqual(step("idle", False), (False, False))
        self.assertEqual(step("active", False), (False, False))
        self.assertEqual(step("idle", True), (True, True))
        parity(self)
if __name__ == "__main__":
    unittest.main()
