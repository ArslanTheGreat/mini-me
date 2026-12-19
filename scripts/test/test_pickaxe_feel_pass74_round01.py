"""Pickaxe feel pass 74 round 01: idle rest matches the head-up hit pose (TEST ONLY)."""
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
class PickaxeFeelPass74Round01Test(unittest.TestCase):
    def test_round_01_idle_head_matches_hit_pose(self):
        c = code(CARRY)
        for s in (
            "PickaxeCarry.FEEL_PASS_74 = 74",
            "PickaxeCarry.REST_HIT_PITCH_DEG = 60",
            "PickaxeCarry.REST_HIT_ROLL_DEG = 0",
            "PickaxeCarry.REST_HEAD_UP = Vector3.new(0.10, 0.96, 0.25).Unit",
        ):
            self.assertIn(s, c)
        v = (0.10, 0.96, 0.25)
        m = math.sqrt(sum(x*x for x in v))
        v = tuple(x/m for x in v)
        hy = math.cos(math.radians(60)) * math.cos(math.radians(45)) - math.sin(math.radians(60)) * (-math.sin(math.radians(45)))
        hz = math.sin(math.radians(60)) * math.cos(math.radians(45)) + math.cos(math.radians(60)) * (-math.sin(math.radians(45)))
        hit = (0.0, hy, hz)
        dot = sum(a*b for a,b in zip(v, hit))
        self.assertGreater(dot, 0.985, "idle rest head axis matches the R6 hit/chamber head-up direction")
        self.assertGreater(v[1], 0.9)
        self.assertGreater(v[2], 0.15)
        self.assertGreater(v[0], 0.05)
        parity(self)
if __name__ == "__main__":
    unittest.main()
