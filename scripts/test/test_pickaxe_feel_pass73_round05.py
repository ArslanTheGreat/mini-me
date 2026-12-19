"""Pickaxe feel pass 73 round 05: gait caps and camera back cap plus Ready print (TEST ONLY)."""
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
class PickaxeFeelPass73Round05Test(unittest.TestCase):
    def test_round_05_gait_and_camera_caps(self) -> None:
        c = code(CARRY)
        for s in (
            "PickaxeCarry.CARRY_GAIT_SIDE_CAP = 0.10",
            "PickaxeCarry.CARRY_CAMERA_BACK_MAX = 0.08",
            "local carryGaitSideCap = math.clamp(tonumber(PickaxeCarry.CARRY_GAIT_SIDE_CAP) or 0.10, 0.02, 0.12)",
            "side = math.clamp(side, -carryGaitSideCap, carryGaitSideCap)",
            "local carryCameraBackMax = math.clamp(tonumber(PickaxeCarry.CARRY_CAMERA_BACK_MAX) or 0.08, 0.02, 0.12)",
            "back = math.clamp(back, -carryBackCap, carryCameraBackMax)",
        ):
            self.assertIn(s, c)
        ret = c.index("return { lift = lift, back = back")
        self.assertLess(c.index("side = math.max(side, carryBodySideMin)"), c.index("side = math.clamp(side, -carryGaitSideCap, carryGaitSideCap)"))
        self.assertLess(c.index("back = math.clamp(back, -carryBackCap, carryBackCap)"), c.index("back = math.clamp(back, -carryBackCap, carryCameraBackMax)"))
        self.assertLess(c.index("back = math.clamp(back, -carryBackCap, carryCameraBackMax)"), ret)
        self.assertIn('print("[Carry] feel pass 73 ready:', c)
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
