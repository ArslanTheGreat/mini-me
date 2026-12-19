"""Pickaxe feel pass 76 round 08: head up re-clamped after the side clearance push (TEST ONLY)."""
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
class PickaxeFeelPass76Round08Test(unittest.TestCase):
    def test_round_08_reclamp_after_side_push(self):
        b = fn(code(CARRY), "local function carryBasis", "local function canonicalShoulderC0")
        x = b.index("if headEndLocal.X < clearHeadSide then")
        y = b.index("if headEndLocal.Y < clearHeadUp then")
        between = b[x:y]
        self.assertIn("local function headUpClamp(v, minUp)", b)
        self.assertIn("re-clamp head up after it", CARRY.read_text(encoding="utf-8"))
        self.assertIn("if headLocal.Y < headMinUp then", between)
        self.assertIn("headLocal = headUpClamp(headLocal, headMinUp)", between)
        self.assertIn("headEndLocal = gripLocal + headLocal * c1X", between)
        self.assertGreater(between.index("if headLocal.Y < headMinUp then"), between.index("if headEndLocal.X < clearHeadSide then"))
        # Side push along +X then renormalise: the up clamp must hold.
        grip = (0.25, 0.45, -0.4)
        h = [0.15, 0.86, 0.25]
        m = math.sqrt(sum(v*v for v in h)); h = [v/m for v in h]
        head_min = 0.86; side = 1.02; c1 = 1.265
        end = [grip[i] + h[i]*c1 for i in range(3)]
        if end[0] < side:
            h = [h[0] + (side - end[0]) / c1, h[1], h[2]]
            m = math.sqrt(sum(v*v for v in h)); h = [v/m for v in h]
        self.assertLess(h[1], head_min, "the side push alone drops up below the limit")
        horizontal = math.sqrt(h[0]*h[0] + h[2]*h[2])
        y_min = head_min / math.sqrt(max(1e-6, 1 - head_min*head_min))
        h = [h[0], max(h[1], horizontal * y_min), h[2]]
        m = math.sqrt(sum(v*v for v in h)); h = [v/m for v in h]
        self.assertGreaterEqual(h[1], head_min - 1e-9, "re-clamp restores the up limit")
        parity(self)
if __name__ == "__main__":
    unittest.main()
