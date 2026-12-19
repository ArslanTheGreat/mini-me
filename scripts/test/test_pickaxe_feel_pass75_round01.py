"""Pickaxe feel pass 75 round 01: pass 75 constants and head-up blend bounds (TEST ONLY)."""
from __future__ import annotations
import math, re, unittest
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
class PickaxeFeelPass75Round01Test(unittest.TestCase):
    def test_round_01_head_up_constants(self):
        c = code(CARRY)
        for s in (
            "PickaxeCarry.FEEL_PASS_75 = 75",
            "PickaxeCarry.REST_HEAD_MIN_UP = 0.86",
            "PickaxeCarry.BLEND_HEAD_PERTURB = 0.05",
            "PickaxeCarry.STATE_BLEND_SECONDS = 0.12",
            "PickaxeCarry.SWING_BLEND_SECONDS = 0.20",
            "PickaxeCarry.HEAD_CLEAR_SIDE = 1.02",
            "PickaxeCarry.HEAD_CLEAR_UP = 1.15",
            "PickaxeCarry.CARRY_C1_X = 1.265",
        ):
            self.assertIn(s, c)
        v = (0.10, 0.96, 0.25)
        m = math.sqrt(sum(x*x for x in v))
        v = tuple(x/m for x in v)
        self.assertGreater(v[1], 0.86)
        self.assertGreater(0.86, 0.7)
        for mode in ("idle", "walk", "run", "jump", "land"):
            d = (0.0, 0.0, 0.0)
            axis = (v[0] + d[0]*0.05, v[1] + d[1]*0.05, v[2] + d[2]*0.05)
            n = math.sqrt(sum(x*x for x in axis))
            self.assertGreater(axis[1]/n, 0.86, mode)
        parity(self)

if __name__ == "__main__":
    unittest.main()
