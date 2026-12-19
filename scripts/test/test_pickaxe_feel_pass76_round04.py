"""Pickaxe feel pass 76 round 04: BLEND_HEAD_PERTURB type guard (TEST ONLY)."""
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
class PickaxeFeelPass76Round04Test(unittest.TestCase):
    def test_round_04_guard(self):
        b = fn(code(CARRY), "local function carryBasis", "local function canonicalShoulderC0")
        self.assertIn('if type(PickaxeCarry.BLEND_HEAD_PERTURB) ~= "number" and type(PickaxeCarry.BLEND_HEAD_PERTURB) ~= "string" then', b)
        self.assertIn("PickaxeCarry.BLEND_HEAD_PERTURB = nil", b)
        self.assertIn("local headPerturb = math.clamp(tonumber(PickaxeCarry.BLEND_HEAD_PERTURB) or 0.05, 0, 0.08)", b)
        self.assertLess(b.index("PickaxeCarry.BLEND_HEAD_PERTURB = nil"), b.index("local headPerturb = math.clamp"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
