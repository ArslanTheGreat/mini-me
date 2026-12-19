"""Pickaxe feel pass 81 round 06: Carry reset sends the swing reset on the current character (TEST ONLY)."""
from __future__ import annotations
import re, unittest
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
class PickaxeFeelPass81Round06Test(unittest.TestCase):
    def test_round_06_carry_reset_signal(self):
        c = code(CARRY)
        r = fn(c, "function PickaxeCarry.reset()", "local function attachInCharacter(character)")
        self.assertIn('current:SetAttribute("HG_PickSwingReset", os.clock())', r)
        self.assertLess(r.index("clearAttributes(current, nil)"), r.index('current:SetAttribute("HG_PickSwingReset", os.clock())'))
        self.assertLess(r.index('current:SetAttribute("HG_PickSwingReset", os.clock())'), r.index("for _, child in ipairs(current:GetChildren()) do"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
