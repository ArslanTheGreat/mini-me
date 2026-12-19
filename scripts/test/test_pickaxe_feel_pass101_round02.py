"""Pickaxe feel pass 101 round 02: carry pass 101 marker and ready print follow pass 100 (TEST ONLY)."""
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
class PickaxeFeelPass101Round02Test(unittest.TestCase):
    def test_round_02_carry_marker(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_101", ct)
        self.assertIn("FEEL_PASS_101", jt)
        self.assertIn("PickaxeCarry.FEEL_PASS_101 = 101", c)
        self.assertLess(c.index("FEEL_PASS_100 = 100"), c.index("FEEL_PASS_101 = 101"))
        self.assertIn('print("[Carry] feel pass 101 ready:', ct)
        self.assertIn("death clears carry pose and lean", ct)
        self.assertIn("teleport keeps stow pose and tier key", ct)
        self.assertIn("stowed tier swap stays stowed on the new tier", ct)
        parity(self)
if __name__ == "__main__":
    unittest.main()
