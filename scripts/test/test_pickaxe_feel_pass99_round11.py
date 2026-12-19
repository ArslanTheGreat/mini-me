"""Pickaxe feel pass 99 round 11: juice wood profile fallback and pickNow exact mapping stay intact (TEST ONLY)."""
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
class PickaxeFeelPass99Round11Test(unittest.TestCase):
    def test_round_11_juice_profile(self):
        c, j = code(CARRY), code(CLIENT)
        ct, jt = txt(CARRY), txt(CLIENT)
        self.assertIn("FEEL_PASS_99", ct)
        self.assertIn("FEEL_PASS_99", jt)
        p = block(j, "local function profileNow()", "local function isDarkTier")
        self.assertIn("local key = tierKeyInHand()", p)
        self.assertIn("local row = Juice.PROFILES[key]", p)
        self.assertIn("return Juice.profile(pickNow()) or Juice.PROFILES.wood", p)
        pick = block(j, "local function pickNow(): number", "local function profileNow()")
        self.assertIn("local exact = tierKeyOf(child)", pick)
        self.assertIn('if type(key) == "string" then', pick)
        self.assertIn("if exact then", pick)
        self.assertNotIn("SetAttribute", j)
        parity(self)
if __name__ == "__main__":
    unittest.main()
