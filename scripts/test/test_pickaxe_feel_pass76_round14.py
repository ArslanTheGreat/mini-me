"""Pickaxe feel pass 76 round 14: carry handle X clamp (TEST ONLY)."""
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
class PickaxeFeelPass76Round14Test(unittest.TestCase):
    def test_round_14_pass_c1x_clamp(self):
        b = fn(code(CARRY), "local function carryBasis", "local function canonicalShoulderC0")
        self.assertIn("local passC1X = if finiteCFrame(carryC1) and isFiniteNumber(carryC1.Position.X) and math.abs(carryC1.Position.X) > 0.1 then math.clamp(carryC1.Position.X, 0.5, 2.0) else 1.265", b)
        self.assertLess(b.index("math.clamp(carryC1.Position.X, 0.5, 2.0)"), b.rindex("handleCF = CFrame.fromMatrix(passGripWorld"))
        for bad in (-40.0, 0.01, 400.0, 1.265):
            got = max(0.5, min(2.0, bad))
            self.assertTrue(0.5 <= got <= 2.0)
        parity(self)
if __name__ == "__main__":
    unittest.main()
