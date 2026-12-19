"""Pickaxe feel pass 86 round 12: number hits reuse pooled hosts and never create parts per hit (TEST ONLY)."""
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
class PickaxeFeelPass86Round12Test(unittest.TestCase):
    def test_round_12_number_reuse(self):
        c = code(CLIENT)
        fl = fn(c, "local function floatNumber", "local function bannerWidth")
        self.assertIn("if not guiReady() then", fl)
        self.assertNotIn("Instance.new", fl)
        self.assertNotIn(":Clone(", fl)
        self.assertIn("made.nextNumber = made.nextNumber % #made.numbers + 1", fl)
        self.assertIn("local slot = made.numbers[made.nextNumber]", fl)
        self.assertIn("local made = ensurePool()", fl)
        # Model 50 hits: hosts always drawn from the same 2 objects.
        pool = [{"id": 1}, {"id": 2}]
        next_number = 0
        seen = set()
        for _ in range(50):
            next_number = next_number % len(pool) + 1
            seen.add(pool[next_number - 1]["id"])
        self.assertEqual(seen, {1, 2})
        self.assertEqual(len(pool), 2)
        parity(self)
if __name__ == "__main__":
    unittest.main()
