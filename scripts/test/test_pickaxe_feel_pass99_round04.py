"""Pickaxe feel pass 99 round 04: carry disabled tool mid swing resets once and clears attributes (TEST ONLY)."""
from __future__ import annotations
import hashlib, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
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
class PickaxeFeelPass99Round04Test(unittest.TestCase):
    def test_round_04_carry_disabled(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_99", ct)
        self.assertIn("FEEL_PASS_99", jt)
        s = c[c.index("if tool.Enabled == false then", c.index("function PickaxeCarry.step(dt)")):c.index("noteTierChange(st, character, tool, tierKeyFor(tool))")]
        self.assertIn("local wasSwing = st.wasSwinging == true or PickaxeCarry.isSwinging(character)", s)
        self.assertIn("writeMidSwingReset(character, wasSwing)", s)
        self.assertEqual(s.count("writeMidSwingReset(character, wasSwing)"), 1)
        h = block(c, "local function writeMidSwingReset", "function PickaxeCarry.step(dt)")
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', h)
        self.assertIn("dropStrayRightGrip(st.arm, st.handle, st.tool)", s)
        self.assertIn("clearAttributes(character, tool)", s)
        parity(self)
if __name__ == "__main__":
    unittest.main()
