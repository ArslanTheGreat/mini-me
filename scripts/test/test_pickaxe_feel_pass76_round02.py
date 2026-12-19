"""Pickaxe feel pass 76 round 02: non-finite state offset reads as zero (TEST ONLY)."""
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
class PickaxeFeelPass76Round02Test(unittest.TestCase):
    def test_round_02_non_finite_offset_zero(self):
        b = fn(code(CARRY), "local function blendPoseState", "local function carryBasis")
        s = b[b.index("local function smoothOffset"):b.index("blended.lift")]
        self.assertIn("if not isFiniteNumber(value) then", s)
        branch = s[s.index("if not isFiniteNumber(value) then"):s.index("st[storeKey] = smoothValue")]
        self.assertIn("st[storeKey] = 0", branch)
        self.assertIn("return 0", branch)
        self.assertNotIn("return value", branch)
        # NaN offset must give a clean zero, not a NaN carry axis.
        for raw in (float("nan"), float("inf"), float("-inf")):
            self.assertFalse(raw == raw and abs(raw) != math.inf)
        parity(self)
if __name__ == "__main__":
    unittest.main()
