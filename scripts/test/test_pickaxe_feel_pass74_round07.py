"""Pickaxe feel pass 74 round 07: pass 73 gait caps preserved and pass 74 print (TEST ONLY)."""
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
class PickaxeFeelPass74Round07Test(unittest.TestCase):
    def test_round_07_gait_caps_and_print(self):
        c = code(CARRY)
        for s in (
            "PickaxeCarry.CARRY_BODY_SIDE_MIN = -0.06",
            "PickaxeCarry.CARRY_GAIT_SIDE_CAP = 0.10",
            "PickaxeCarry.CARRY_CAMERA_BACK_MAX = 0.08",
            "PickaxeCarry.CARRY_HEAD_CAP = 0.08",
            "PickaxeCarry.REST_OUT_DEG = 4",
            "PickaxeCarry.REST_CLEAR_SIDE = 0.04",
            "PickaxeCarry.REST_CLEAR_LIFT = 0.03",
        ):
            self.assertIn(s, c)
        self.assertIn("PickaxeCarry.FEEL_PASS_74 = 74", c)
        self.assertIn('print("[Carry] feel pass 74 ready:', c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
