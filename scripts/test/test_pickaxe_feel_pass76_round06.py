"""Pickaxe feel pass 76 round 06: HEAD_CLEAR_UP type guard (TEST ONLY)."""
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
class PickaxeFeelPass76Round06Test(unittest.TestCase):
    def test_round_06_guard(self):
        b = fn(code(CARRY), "local function carryBasis", "local function canonicalShoulderC0")
        self.assertIn('if type(PickaxeCarry.HEAD_CLEAR_UP) ~= "number" and type(PickaxeCarry.HEAD_CLEAR_UP) ~= "string" then', b)
        self.assertIn("PickaxeCarry.HEAD_CLEAR_UP = nil", b)
        self.assertIn("local clearHeadUp = math.clamp(tonumber(PickaxeCarry.HEAD_CLEAR_UP) or 1.15, 0.8, 1.6)", b)
        self.assertLess(b.index("PickaxeCarry.HEAD_CLEAR_UP = nil"), b.index("local clearHeadUp = math.clamp"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
