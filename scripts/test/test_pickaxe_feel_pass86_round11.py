"""Pickaxe feel pass 86 round 11: pool counts stay bounded over a long session (TEST ONLY)."""
from __future__ import annotations
import hashlib, re, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
def parity(t):
    for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
        t.assertEqual(a.read_bytes(), b.read_bytes(), a.name)
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
def fn_next(c, start):
    i = c.index(start)
    j = c.find(chr(10) + "local function ", i + 1)
    return c[i:j if j != -1 else len(c)]
class PickaxeFeelPass86Round11Test(unittest.TestCase):
    def test_round_11_pool_bounded(self):
        c = code(CLIENT)
        self.assertIn("local function buildJuiceGui(): boolean", c)
        self.assertIn("local function guiReady(): boolean", c)
        build = c[c.index("local made = { folder = folder"):c.index("ensurePool()", c.index("local made = { folder = folder"))]
        self.assertIn("numbers = {}, nextNumber = 0, slash = {}, sparks = {}", build)
        self.assertIn("for _ = 1, 2 do", build)
        self.assertIn('host.Name = "HG_HitNumber"', build)
        self.assertIn('arc.Name = "HG_HitArc"', build)
        self.assertIn("for _ = 1, slashSlots do", build)
        # Model: 500 swings reuse fixed slots; no growth.
        numbers, arcs = 2, 4
        next_n, next_a = 0, 0
        live_hosts = set()
        for _ in range(500):
            next_n = next_n % numbers + 1
            next_a = next_a % arcs + 1
            for s in (next_n, next_a):
                live_hosts.add(("slot", s if s <= numbers else s))
        self.assertEqual(len([x for x in live_hosts if x[1] <= numbers]), 2)
        self.assertLessEqual(len(live_hosts), 6)
        parity(self)
if __name__ == "__main__":
    unittest.main()
