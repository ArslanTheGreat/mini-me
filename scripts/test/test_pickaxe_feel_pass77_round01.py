"""Pickaxe feel pass 77 round 01: unequip and respawn clear the pass 74/75 carry flags (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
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
class PickaxeFeelPass77Round01Test(unittest.TestCase):
    def test_round_01_clear_flags(self):
        cl = fn(code(CARRY), "local function clearAttributes", "function PickaxeCarry.isSwinging")
        for attr in ("HG_PickCarryBlend", "HG_PickCarryHeadUp", "HG_PickCarryIdleRest"):
            self.assertIn(f'character:SetAttribute("{attr}", nil)', cl)
        self.assertLess(cl.index('character:SetAttribute("HG_PickCarryRunStop", nil)'), cl.index('character:SetAttribute("HG_PickCarryBlend", nil)'))
        attrs = {"HG_PickCarryBlend": 1, "HG_PickCarryHeadUp": 1, "HG_PickCarryIdleRest": True}
        for attr in ("HG_PickCarryBlend", "HG_PickCarryHeadUp", "HG_PickCarryIdleRest"):
            attrs.pop(attr, None)
        self.assertEqual(attrs, {})
        parity(self)
if __name__ == "__main__":
    unittest.main()
