"""Pickaxe feel pass 79 round 06: a late old-tool unequip keeps the active character and tool flags (TEST ONLY)."""
from __future__ import annotations
import unittest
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
class PickaxeFeelPass79Round06Test(unittest.TestCase):
    def test_round_06_mismatch_keeps_active(self):
        de = fn(code(CARRY), "function PickaxeCarry.detach(tool, character)", "function PickaxeCarry.reset()")
        st0 = de.index("if st.tool ~= tool or (character and st.character ~= character) then")
        blk = de[st0:de.index("clearAttributes(character, tool)", de.index("else", st0)) + 34]
        self.assertIn("if character and st.character == character then", blk)
        self.assertIn("clearAttributes(nil, tool)", blk)
        self.assertIn("else", blk)
        self.assertIn("clearAttributes(character, tool)", blk)
        self.assertLess(blk.index("clearAttributes(nil, tool)"), blk.index("clearAttributes(character, tool)"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
