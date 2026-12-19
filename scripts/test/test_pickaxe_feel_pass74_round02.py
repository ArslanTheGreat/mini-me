"""Pickaxe feel pass 74 round 02: carry basis torso-space idle rest block (TEST ONLY)."""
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
class PickaxeFeelPass74Round02Test(unittest.TestCase):
    def test_round_02_carry_basis_torso_space_rest(self):
        c = code(CARRY)
        fn = c[c.index("local function carryBasis"):c.index("local function canonicalShoulderC0")]
        for s in (
            "local torsoRot = if finiteCFrame(torsoCFrame) then torsoCFrame.Rotation else CFrame.identity",
            "local restHeadWorld = torsoRot:VectorToWorldSpace(PickaxeCarry.REST_HEAD_UP)",
            "local passGripWorld = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)",
            "local passBack = torsoRot:VectorToWorldSpace(Vector3.new(0, 0, 1))",
            "handleCF = CFrame.fromMatrix(passGripWorld + passHeadWorld * passC1X, passButt, passAcross, passTips)",
        ):
            self.assertIn(s, fn)
        old = "handleCF = handleCF * CFrame.Angles(0, 0, math.rad(math.clamp(restOutDeg, -10, 10)))"
        new = "local passGripWorld = torsoPos + torsoRot:VectorToWorldSpace(grip - torsoPos)"
        self.assertLess(fn.index(old), fn.index(new))
        self.assertLess(fn.index(new), fn.index("local c1 = if finiteCFrame(carryC1)"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
