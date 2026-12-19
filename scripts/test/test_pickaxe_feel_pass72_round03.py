"""Pickaxe feel pass 72 round 03: idle rest tilt yaw roll (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects/hidden-gems-beta/src"
MAP = ROOT / "projects/hidden-gems"
CARRY = BETA / "client/PickaxeCarry.luau"
JUICE = BETA / "shared/PickaxeJuice.luau"
CLIENT = BETA / "client/PickaxeJuiceClient.luau"
def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())
class PickaxeFeelPass72Round03Test(unittest.TestCase):
    def test_round_03_idle_rest_angles(self) -> None:
        c = code(CARRY)
        for s in (
            "PickaxeCarry.REST_TILT_DEG = 6",
            "PickaxeCarry.REST_YAW_DEG = -4",
            "PickaxeCarry.REST_ROLL_DEG = -8",
            "handleCF = CFrame.fromMatrix(grip + shaft * 1.265, buttAxis, acrossAxis, tipsAxis) * CFrame.Angles(math.rad(math.clamp(restTiltDeg, -15, 15)), math.rad(math.clamp(restYawDeg, -15, 15)), math.rad(math.clamp(restRollDeg, -15, 15)))",
        ):
            self.assertIn(s, c)
        fn = c[c.index("local rawShaft = shaftAxis + Vector3.new(bend, headLift, headBack)"):c.index("local function canonicalShoulderC0")]
        self.assertLess(fn.index("local restTiltDeg"), fn.index("handleCF = CFrame.fromMatrix"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau"), (CARRY, MAP/"Client/PickaxeCarry.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
