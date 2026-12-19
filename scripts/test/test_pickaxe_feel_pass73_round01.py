"""Pickaxe feel pass 73 round 01: idle rest outward roll (TEST ONLY)."""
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
class PickaxeFeelPass73Round01Test(unittest.TestCase):
    def test_round_01_idle_rest_outward_roll(self) -> None:
        c = code(CARRY)
        for s in (
            "PickaxeCarry.REST_OUT_DEG = 4",
            "local restOutDeg = tonumber(PickaxeCarry.REST_OUT_DEG) or 4",
            "if not isFiniteNumber(restOutDeg) then",
            "handleCF = handleCF * CFrame.Angles(0, 0, math.rad(math.clamp(restOutDeg, -10, 10)))",
        ):
            self.assertIn(s, c)
        old = "handleCF = CFrame.fromMatrix(grip + shaft * 1.265, buttAxis, acrossAxis, tipsAxis) * CFrame.Angles(math.rad(math.clamp(restTiltDeg, -15, 15)), math.rad(math.clamp(restYawDeg, -15, 15)), math.rad(math.clamp(restRollDeg, -15, 15)))"
        new = "handleCF = handleCF * CFrame.Angles(0, 0, math.rad(math.clamp(restOutDeg, -10, 10)))"
        self.assertLess(c.index(old), c.index(new))
        self.assertLess(c.index(new), c.index("local c1 = if finiteCFrame(carryC1)"))
        for a, b in ((CARRY, MAP/"Client/PickaxeCarry.luau"), (JUICE, MAP/"Shared/PickaxeJuice.luau"), (CLIENT, MAP/"Client/PickaxeJuiceClient.luau")):
            self.assertEqual(a.read_bytes(), b.read_bytes())
if __name__ == "__main__":
    unittest.main()
