"""Pickaxe feel pass 87 round 19: scope, parity, protected files and ready print (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
SERVER = BETA / "server/PhysicalMining.luau"
def raw(path: Path) -> str:
    return path.read_text(encoding="utf-8")
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in raw(path).splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (SERVER, MAP/"Server/PhysicalMining.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass87Round19Test(unittest.TestCase):
    def test_round_19_scope(self):
        parity(self)
        c = code(CLIENT)
        self.assertNotIn("SetAttribute", c)
        self.assertNotIn("R15", c)
        self.assertNotIn(".Transform", c)
        self.assertEqual(hashlib.sha256(JUICE.read_bytes()).hexdigest()[:16], "3a55f902fdc2262a")
        self.assertEqual(hashlib.sha256(CARRY.read_bytes()).hexdigest()[:16], "74f1da1608191553")
        raw_c = raw(CLIENT)
        lines = [l for l in raw_c.splitlines() if "[Juice] feel pass 87 ready:" in l]
        self.assertEqual(len(lines), 1)
        self.assertLess(raw_c.index("[Juice] feel pass 86 ready:"), raw_c.index("[Juice] feel pass 87 ready:"))
        for word in ("one click makes one look", "breaking hit", "late or early break event", "LastHitPoints"):
            self.assertIn(word, lines[0])
        self.assertIn("lastBreakShown = false", c)
if __name__ == "__main__":
    unittest.main()
