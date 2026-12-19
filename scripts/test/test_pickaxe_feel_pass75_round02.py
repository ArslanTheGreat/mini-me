"""Pickaxe feel pass 75 round 02: carryBasis blends state head terms and clamps head up (TEST ONLY)."""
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
class PickaxeFeelPass75Round02Test(unittest.TestCase):
    def test_round_02_carry_basis_head_blend(self):
        c = code(CARRY)
        b = fn(c, "local function carryBasis", "local function canonicalShoulderC0")
        for s in (
            "local headMinUp = math.clamp(tonumber(PickaxeCarry.REST_HEAD_MIN_UP) or 0.86, 0.7, 0.98)",
            "local headPerturb = math.clamp(tonumber(PickaxeCarry.BLEND_HEAD_PERTURB) or 0.05, 0, 0.08)",
            "local headLocal = torsoRot:Inverse():VectorToWorldSpace(passHeadWorld + Vector3.new(stateBend, stateLift, stateBack) * headPerturb)",
            "if headLocal.Y < headMinUp then",
            "passHeadWorld = torsoRot:VectorToWorldSpace(headLocal).Unit",
        ):
            self.assertIn(s, b)
        self.assertLess(b.index("local passHeadWorld = passHead.Unit"), b.index("local headMinUp"))
        self.assertLess(b.index("local headPerturb"), b.index("local passGripWorld"))
        self.assertLess(b.index("passHeadWorld = torsoRot:VectorToWorldSpace(headLocal).Unit"), b.index("handleCF = CFrame.fromMatrix(passGripWorld"))
        parity(self)

if __name__ == "__main__":
    unittest.main()
