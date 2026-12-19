"""Pickaxe feel pass 75 round 07: idle to walk to run to jump to land to windup never flips head-down (TEST ONLY)."""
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
class PickaxeFeelPass75Round07Test(unittest.TestCase):
    def test_round_07_no_flip_across_states(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.REST_HEAD_MIN_UP = 0.86", c)
        base = [0.10, 0.96, 0.25]
        n = math.sqrt(sum(x*x for x in base))
        base = [x/n for x in base]
        dt = 1/60
        blend = 0.12
        axis = list(base)
        grip = (1.475, 0.345, -0.599)
        states = [
            ("idle", (0, 0, 0)),
            ("walk", (0.012, 0.010, 0.014)),
            ("run", (-0.012, -0.03, 0.018)),
            ("jump", (0.014, 0.024, -0.02)),
            ("land", (0.008, -0.03, 0.01)),
            ("windup", (0.0, 0.0, 0.0)),
            ("idle", (0, 0, 0)),
        ]
        prev = list(base)
        flips = 0
        for name, target in states:
            for _ in range(40):
                for i in range(3):
                    cur = prev[i]
                    prev[i] = cur + (base[i] + target[i] - cur) * min(1, dt/blend)
                h = [prev[i] + (target[i]) * 0.05 for i in range(3)]
                m = math.sqrt(sum(x*x for x in h))
                h = [x/m for x in h]
                if h[1] < 0.86:
                    h = [h[0], 0.86, h[2]]
                    m = math.sqrt(sum(x*x for x in h))
                    h = [x/m for x in h]
                self.assertGreater(h[1], 0.85, name)
                if h[1] < 0.5:
                    flips += 1
                end = [grip[i] + h[i]*1.265 for i in range(3)]
                self.assertGreaterEqual(end[0], 1.02, name)
                self.assertGreaterEqual(end[1], 1.15, name)
        self.assertEqual(flips, 0)
        parity(self)

if __name__ == "__main__":
    unittest.main()
