"""Pickaxe feel pass 81 round 05: Carry attach starts the reported stage at one (TEST ONLY)."""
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
class PickaxeFeelPass81Round05Test(unittest.TestCase):
    def test_round_05_carry_attach_stage_one(self):
        c = code(CARRY)
        at = fn(c, "function PickaxeCarry.attach(tool, character)", "function PickaxeCarry.detach(tool, character)")
        self.assertIn('character:SetAttribute("HG_PickCarryStage", 1)', at)
        self.assertLess(at.index("clearAttributes(character, tool)"), at.index('character:SetAttribute("HG_PickCarryStage", 1)'))
        self.assertLess(at.index('character:SetAttribute("HG_PickCarryStage", 1)'), at.index("local st = {"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
