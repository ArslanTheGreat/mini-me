"""Pickaxe feel pass 83 round 02: Carry phoneNow needs touch and a phone viewport; small desktop is not a phone (TEST ONLY)."""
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
class PickaxeFeelPass83Round02Test(unittest.TestCase):
    def test_round_02_carry_threshold_source(self):
        c = code(CARRY)
        h = fn(c, "local function phoneNow(): boolean", "local function clearAttributes")
        self.assertIn("local shortSide = width > 0 and height > 0 and math.min(width, height) <= minView", h)
        self.assertIn("local bothSmall = width > 0 and height > 0 and width <= maxView and height <= maxView", h)
        self.assertIn("local small = shortSide or bothSmall", h)
        self.assertIn("return touch and (small or width <= 0 or height <= 0)", h)
        self.assertNotIn("or small\n", h)
        self.assertNotIn(") or small", h)
        parity(self)
if __name__ == "__main__":
    unittest.main()
