"""Pickaxe feel pass 99 round 08: carry join or rejoin load resets leftover lean and carry flags before attach (TEST ONLY)."""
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
class PickaxeFeelPass99Round08Test(unittest.TestCase):
    def test_round_08_carry_load(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_99", ct)
        self.assertIn("FEEL_PASS_99", jt)
        load = block(c, 'PickaxeCarry.reset()\nlocal ok, loadErr = pcall', "if not ok then\n\twarn(\"[Pick] carry attach failed")
        self.assertLess(c.index("PickaxeCarry.reset()\nlocal ok, loadErr = pcall"), c.index("attachInCharacter(char)"))
        self.assertIn("local ok, loadErr = pcall(function()", load)
        r = block(c, "function PickaxeCarry.reset()", "local function attachInCharacter")
        self.assertIn("restore(st)", r)
        self.assertIn("clearAttributes(st.character, st.tool)", r)
        self.assertIn("clearAttributes(current, nil)", r)
        self.assertIn('current:SetAttribute("HG_PickSwingReset", os.clock())', r)
        self.assertIn("Pickaxe feel pass 99", ct)
        parity(self)
if __name__ == "__main__":
    unittest.main()
