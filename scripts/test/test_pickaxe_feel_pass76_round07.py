"""Pickaxe feel pass 76 round 07: CARRY_C1_X type guard and upper clamp (TEST ONLY)."""
from __future__ import annotations
import math, unittest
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
class PickaxeFeelPass76Round07Test(unittest.TestCase):
    def test_round_07_guard(self):
        b = fn(code(CARRY), "local function carryBasis", "local function canonicalShoulderC0")
        self.assertIn('if type(PickaxeCarry.CARRY_C1_X) ~= "number" and type(PickaxeCarry.CARRY_C1_X) ~= "string" then', b)
        self.assertIn("PickaxeCarry.CARRY_C1_X = nil", b)
        self.assertIn("local c1X = tonumber(PickaxeCarry.CARRY_C1_X) or 1.265", b)
        self.assertLess(b.index("PickaxeCarry.CARRY_C1_X = nil"), b.index("local c1X = tonumber"))
        self.assertLess(b.index("c1X = math.clamp(c1X, 0.5, 2.0)"), b.index("local headEndLocal"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
