"""Pickaxe feel pass 74 round 06: head end clear of cheek shoulder and torso (TEST ONLY)."""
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
class PickaxeFeelPass74Round06Test(unittest.TestCase):
    def test_round_06_head_clearance(self):
        c = code(CARRY)
        self.assertIn("PickaxeCarry.REST_HEAD_UP = Vector3.new(0.10, 0.96, 0.25).Unit", c)
        v = (0.10, 0.96, 0.25)
        m = math.sqrt(sum(x*x for x in v))
        h = tuple(x/m for x in v)
        grip = (1.4750339071804013, 0.34509763896291257, -0.5989557960100711)
        head_end = tuple(grip[i] + h[i]*2.915 for i in range(3))
        self.assertGreater(head_end[0], 1.5, "head end stays right of the head block")
        self.assertGreater(head_end[1], 2.9, "head end rises clearly above the shoulder")
        self.assertGreater(head_end[2], 0.05, "head end sits behind the shoulder")
        self.assertFalse(-1.0 < head_end[0] < 1.0 and 1.0 < head_end[1] < 2.5 and -0.6 < head_end[2] < 0.6,
                         "head end clear of cheek, shoulder and torso")
        parity(self)
if __name__ == "__main__":
    unittest.main()
