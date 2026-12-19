"""Pickaxe feel pass 98 round 03: carry noteTierChange writes new tier and one swing reset clears old lean (TEST ONLY)."""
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
class PickaxeFeelPass98Round03Test(unittest.TestCase):
    def test_round_03_carry_note(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        doc = txt(DOC)
        self.assertIn("FEEL_PASS_98", ct)
        self.assertIn("FEEL_PASS_98", jt)
        h = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn('character:SetAttribute("HG_PickCarryTier", tierNow)', h)
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', h)
        self.assertEqual(h.count("HG_PickSwingReset"), 1)
        self.assertIn("st.wasSwinging = false", h)
        self.assertIn("st.drop = 0", h)
        self.assertIn("st.swingLean = 0", h)
        self.assertIn("st.swingLift = 0", h)
        self.assertIn("return true", h)
        parity(self)
if __name__ == "__main__":
    unittest.main()
