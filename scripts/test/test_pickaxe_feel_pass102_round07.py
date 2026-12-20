"""Pickaxe feel pass 102 round 07: carry and juice pass 102 markers and ready prints follow pass 101 (TEST ONLY)."""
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
class PickaxeFeelPass102Round07Test(unittest.TestCase):
    def test_round_07_markers(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_102", ct)
        self.assertIn("FEEL_PASS_102", jt)
        self.assertIn("local FEEL_PASS_102 = 102", c)
        self.assertIn("PickaxeCarry.FEEL_PASS_102 = 102", c)
        self.assertLess(c.index("FEEL_PASS_101 = 101"), c.index("FEEL_PASS_102 = 102"))
        self.assertIn('print("[Carry] feel pass 102 ready:', ct)
        for word in ("drag never arcs", "fast swaps", "no second attach or ghost", "tool swap on impact", "per-tier grip X", "in hand and stowed"):
            self.assertIn(word, ct)
        self.assertIn("local FEEL_PASS_102 = 102", j)
        self.assertLess(j.index("FEEL_PASS_101 = 101"), j.index("FEEL_PASS_102 = 102"))
        self.assertIn('print("[Juice] feel pass 102 ready:', jt)
        for word in ("mouse drag never arcs", "fast swaps", "no ghost", "impact frame", "no live swing"):
            self.assertIn(word, jt)
        self.assertLess(ct.index("[Carry] feel pass 101 ready:"), ct.index("[Carry] feel pass 102 ready:"))
        self.assertLess(jt.index("[Juice] feel pass 101 ready:"), jt.index("[Juice] feel pass 102 ready:"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
