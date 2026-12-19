"""Pickaxe feel pass 100 round 20: rejoin and tier reset signals stand for pattern and lane scope is clean (TEST ONLY)."""
from __future__ import annotations
import hashlib, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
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
class PickaxeFeelPass100Round20Test(unittest.TestCase):
    def test_round_20_guards(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_100", ct)
        self.assertIn("FEEL_PASS_100", jt)
        nt = block(c, "local function noteTierChange", "function PickaxeCarry.step(dt)")
        self.assertIn('character:SetAttribute("HG_PickSwingReset", os.clock())', nt)
        r = block(c, "function PickaxeCarry.reset()", "local function attachInCharacter")
        self.assertIn('current:SetAttribute("HG_PickSwingReset", os.clock())', r)
        self.assertEqual(j.count("SetAttribute"), 0)
        self.assertEqual(jt.count("SetAttribute"), 0)
        self.assertNotIn("Right Shoulder.Transform", c)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        self.assertNotIn("FEEL_PASS_100", txt(BETA/"server/PhysicalMining.luau"))
        self.assertNotIn("FEEL_PASS_100", txt(BETA/"shared/PickaxeSwing.luau"))
        self.assertNotIn("FEEL_PASS_100", txt(BETA/"server/Save.luau"))
        self.assertNotIn("FEEL_PASS_100", txt(MINELIFE))
        self.assertNotIn("FEEL_PASS_100", txt(BETA/"shared/PickaxeJuice.luau"))
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "67db11f168ba770b")
        parity(self)
if __name__ == "__main__":
    unittest.main()
