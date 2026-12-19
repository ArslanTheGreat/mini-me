"""Pickaxe feel pass 82 round 05: Carry step reads phone layout and reports the flag; state starts non-phone (TEST ONLY)."""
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
class PickaxeFeelPass82Round05Test(unittest.TestCase):
    def test_round_05_step_phone_attr(self):
        c = code(CARRY)
        s = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("st.phone = phoneNow()", s)
        self.assertIn('character:SetAttribute("HG_PickCarryPhone", st.phone == true)', s)
        self.assertLess(s.index("st.phone = phoneNow()"), s.index("local joint = resolve(st)"))
        self.assertLess(s.index('character:SetAttribute("HG_PickCarryTier", tierKeyFor(tool))'), s.index('character:SetAttribute("HG_PickCarryPhone", st.phone == true)'))
        at = fn(c, "local st = {", "st.air = startAir")
        self.assertIn("phone = false,", at)
        parity(self)
if __name__ == "__main__":
    unittest.main()
