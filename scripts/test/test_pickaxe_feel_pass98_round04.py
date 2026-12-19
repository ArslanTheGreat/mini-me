"""Pickaxe feel pass 98 round 04: carry step checks tier change before pose and initializes tierKey in attach (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
DOC = ROOT / "docs/PICKAXE-FEEL-PASS98.md"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def txt(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def block(s, start, end):
    i = s.index(start)
    return s[i:s.index(end, i + len(start))]
def nblock(s, start):
    i = s.index(start)
    j = s.find("\nlocal function ", i + len(start))
    return s[i:] if j < 0 else s[i:j]
class PickaxeFeelPass98Round04Test(unittest.TestCase):
    def test_round_04_carry_step(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_98", ct)
        self.assertIn("FEEL_PASS_98", jt)
        s = block(c, "function PickaxeCarry.step(dt)", "HG_PickCarryPhone")
        self.assertIn("noteTierChange(st, character, tool, tierKeyFor(tool))", s)
        self.assertLess(s.index("noteTierChange"), s.index("local joint = resolve(st)"))
        self.assertIn("tierKey = tierKeyFor(tool)", nblock(c, "function PickaxeCarry.attach(tool, character)"))
        self.assertIn("local FEEL_PASS_98 = 98", c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
