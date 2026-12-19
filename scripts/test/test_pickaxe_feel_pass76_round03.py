"""Pickaxe feel pass 76 round 03: REST_HEAD_MIN_UP type guard (TEST ONLY)."""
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
class PickaxeFeelPass76Round03Test(unittest.TestCase):
    def test_round_03_guard(self):
        b = fn(code(CARRY), "local function carryBasis", "local function canonicalShoulderC0")
        self.assertIn('if type(PickaxeCarry.REST_HEAD_MIN_UP) ~= "number" and type(PickaxeCarry.REST_HEAD_MIN_UP) ~= "string" then', b)
        self.assertIn("PickaxeCarry.REST_HEAD_MIN_UP = nil", b)
        self.assertIn("local headMinUp = math.clamp(tonumber(PickaxeCarry.REST_HEAD_MIN_UP) or 0.86, 0.7, 0.98)", b)
        self.assertLess(b.index("PickaxeCarry.REST_HEAD_MIN_UP = nil"), b.index("local headMinUp = math.clamp"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
