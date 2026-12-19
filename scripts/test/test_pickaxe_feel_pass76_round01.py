"""Pickaxe feel pass 76 round 01: blendPoseState guards state and blend seconds (TEST ONLY)."""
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
class PickaxeFeelPass76Round01Test(unittest.TestCase):
    def test_round_01_blend_state_guard(self):
        b = fn(code(CARRY), "local function blendPoseState", "local function carryBasis")
        guard = 'if type(st) ~= "table" or type(feel) ~= "table" then'
        self.assertIn(guard, b)
        self.assertIn('if type(PickaxeCarry.STATE_BLEND_SECONDS) ~= "number" and type(PickaxeCarry.STATE_BLEND_SECONDS) ~= "string" then', b)
        self.assertIn("PickaxeCarry.STATE_BLEND_SECONDS = nil", b)
        self.assertLess(b.index(guard), b.index("for key, value in pairs(feel)"))
        self.assertLess(b.index("PickaxeCarry.STATE_BLEND_SECONDS = nil"), b.index("local stateBlend = math.clamp"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
