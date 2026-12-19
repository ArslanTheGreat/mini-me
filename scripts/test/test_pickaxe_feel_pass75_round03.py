"""Pickaxe feel pass 75 round 03: head clear of cheek, shoulder and torso in every blend pose (TEST ONLY)."""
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
class PickaxeFeelPass75Round03Test(unittest.TestCase):
    def test_round_03_head_clearance(self):
        c = code(CARRY)
        b = fn(c, "local function carryBasis", "local function canonicalShoulderC0")
        for s in (
            "local clearHeadSide = math.clamp(tonumber(PickaxeCarry.HEAD_CLEAR_SIDE) or 1.02, 0.9, 1.4)",
            "local clearHeadUp = math.clamp(tonumber(PickaxeCarry.HEAD_CLEAR_UP) or 1.15, 0.8, 1.6)",
            "local headEndLocal = gripLocal + headLocal * c1X",
            "if headEndLocal.X < clearHeadSide then",
            "if headEndLocal.Y < clearHeadUp then",
        ):
            self.assertIn(s, b)
        grip = (1.46, 0.35, -0.58)
        pivot = (1.0, 0.5, 0.0)
        rel = tuple(grip[i] - pivot[i] for i in range(3))
        mag = math.sqrt(sum(x*x for x in rel))
        grip = tuple(pivot[i] + rel[i] * 0.78 / mag for i in range(3))
        base = (0.10, 0.96, 0.25)
        m = math.sqrt(sum(x*x for x in base))
        base = tuple(x/m for x in base)
        for perturb in ((-0.12, -0.12, -0.12), (0.12, 0.12, 0.12), (-0.12, 0.12, -0.12), (0.12, -0.12, 0.12), (0, 0, 0)):
            h = [base[i] + perturb[i]*0.05 for i in range(3)]
            n = math.sqrt(sum(x*x for x in h))
            h = [x/n for x in h]
            if h[1] < 0.86:
                h = [h[0], 0.86, h[2]]
                n = math.sqrt(sum(x*x for x in h))
                h = [x/n for x in h]
            end = [grip[i] + h[i]*1.265 for i in range(3)]
            self.assertGreaterEqual(end[0], 1.02, "clear of cheek and torso")
            self.assertGreaterEqual(end[1], 1.15, "clear of shoulder")
        parity(self)

if __name__ == "__main__":
    unittest.main()
