"""Pickaxe feel pass 91 round 18: all attribute reads have writers (TEST ONLY)."""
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
class Pass91Round18(unittest.TestCase):
    def test_round_18(self):
        writers = set()
        # Pickaxe feel pass 94: the map server Ride.luau writes HG_Ride; scan map scripts with BETA scripts for writer names.
        for base in (BETA, MAP):
            for p in base.rglob("*.luau"):
                writers.update(re.findall(r':SetAttribute\(\s*"([^"]+)"', raw(p)))
        for f in (CARRY, CLIENT):
            t = code(f)
            reads = set(re.findall(r':GetAttribute\(\s*"([^"]+)"', t))
            self.assertTrue(reads, f.name)
            for name in sorted(reads):
                self.assertIn(name, writers, f.name + " reads attribute with no writer: " + name)
        self.assertIn("PickaxeCarry.FEEL_PASS_91 = 91", code(CARRY))
        self.assertIn("local FEEL_PASS_91 = 91", code(CLIENT))
if __name__ == "__main__":
    unittest.main()
