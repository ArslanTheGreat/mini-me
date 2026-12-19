"""Pickaxe feel pass 82 round 04: clearAttributes clears the phone layout flag (TEST ONLY)."""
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
class PickaxeFeelPass82Round04Test(unittest.TestCase):
    def test_round_04_clear_phone_attr(self):
        c = code(CARRY)
        cl = fn(c, "local function clearAttributes(character, tool)", "function PickaxeCarry.isSwinging")
        self.assertIn('character:SetAttribute("HG_PickCarryPhone", nil)', cl)
        self.assertLess(cl.index('character:SetAttribute("HG_PickCarryTier", nil)'), cl.index('character:SetAttribute("HG_PickCarryPhone", nil)'))
        self.assertLess(cl.index('character:SetAttribute("HG_PickCarryPhone", nil)'), cl.index("if tool then"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
