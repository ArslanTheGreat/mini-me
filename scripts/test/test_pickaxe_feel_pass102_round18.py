"""Pickaxe feel pass 102 round 18: protected geometry files stay unedited and carry outside-lane note stands (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
MINELIFE = BETA / "client/MineLifeClient.luau"
PICKAXE = BETA / "shared/Pickaxe.luau"
TOOLS = BETA / "shared/Tools.luau"
SAVE = BETA / "server/Save.luau"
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
class PickaxeFeelPass102Round18Test(unittest.TestCase):
    def test_round_18_protected(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        self.assertEqual(len(JUICE.read_bytes()), 39766)
        for path in (MINELIFE, PICKAXE, TOOLS, SAVE, BETA/"shared/PickaxeJuice.luau", BETA/"shared/PickaxeSwing.luau"):
            self.assertNotIn("FEEL_PASS_102", txt(path))
        self.assertIn("CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", txt(PICKAXE))
        self.assertIn("handle.Size = before * factor", txt(PICKAXE))
        self.assertNotIn("SetAttribute", j)
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        self.assertIn("ToolId", txt(TOOLS))
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        parity(self)
if __name__ == "__main__":
    unittest.main()
