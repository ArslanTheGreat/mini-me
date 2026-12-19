"""Pickaxe feel pass 75 round 11: pass 73/74 constants and values kept (TEST ONLY)."""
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
class PickaxeFeelPass75Round11Test(unittest.TestCase):
    def test_round_11_pass73_74_kept(self):
        c = code(CARRY)
        j = code(JUICE)
        for s in (
            "PickaxeCarry.FEEL_PASS_74 = 74",
            "PickaxeCarry.REST_HIT_PITCH_DEG = 60",
            "PickaxeCarry.REST_HIT_ROLL_DEG = 0",
            "PickaxeCarry.REST_HEAD_UP = Vector3.new(0.10, 0.96, 0.25).Unit",
            "PickaxeCarry.REST_OUT_DEG = 4",
            "PickaxeCarry.REST_CLEAR_SIDE = 0.04",
            "PickaxeCarry.REST_CLEAR_LIFT = 0.03",
            "PickaxeCarry.CARRY_BODY_SIDE_MIN = -0.06",
            "PickaxeCarry.CARRY_GAIT_SIDE_CAP = 0.10",
            "PickaxeCarry.CARRY_CAMERA_BACK_MAX = 0.08",
            "PickaxeCarry.CARRY_HEAD_CAP = 0.08",
            "local function dropStrayRightGrip(arm, handle, tool)",
            "joint.C0 = keepWorld * joint.C0",
        ):
            self.assertIn(s, c)
        for s in (
            "slashVertical = 1,",
            "slashVerticalSpan = 0.92,",
            "slashWhite = 0.82,",
            "slashWhiteCore = 0.55,",
            "slashWhiteRim = 0.12,",
            "slashVerticalRight = 0.10,",
            "slashVerticalLift = 0.06,",
            "slashVerticalEdge = 0.22,",
            "impactPopBoost = 0.15,",
            "impactFirstPop = 0.20,",
            "impactFollowPop = 0.10,",
            "impactStarWhite = 0.25,",
            "impactStarHold = 0.045,",
            "impactStarPunch = 0.08,",
            "impactFramePop = 0.18,",
            "impactBarPop = 0.15,",
            "impactHoldAdd = 0.015,",
            "slashSeconds = 1.0,",
        ):
            self.assertIn(s, j)
        for p in ("test_pickaxe_feel_pass73_base.py", "test_pickaxe_feel_pass74_base.py", "test_pickaxe_feel_pass74_round01.py"):
            self.assertTrue((ROOT / "scripts/test" / p).exists(), p)
        parity(self)

if __name__ == "__main__":
    unittest.main()
