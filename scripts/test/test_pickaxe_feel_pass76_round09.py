"""Pickaxe feel pass 76 round 09: final head axis is finite and above the up limit (TEST ONLY)."""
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
def fn(c, start, end):
    return c[c.index(start):c.index(end)]
class PickaxeFeelPass76Round09Test(unittest.TestCase):
    def test_round_09_final_head_finite(self):
        b = fn(code(CARRY), "local function carryBasis", "local function canonicalShoulderC0")
        self.assertIn("local okFinalHead, finalHead = finiteVector3(headLocal)", b)
        self.assertIn("if not okFinalHead or not finalHead or finalHead.Magnitude < 0.05 or finalHead.Y < headMinUp then", b)
        self.assertIn("headLocal = PickaxeCarry.REST_HEAD_UP", b)
        self.assertIn("local pushed = Vector3.new(headLocal.X, headLocal.Y + (clearHeadUp - headEndLocal.Y) / c1X, headLocal.Z)", b)
        self.assertIn("if pushed.Magnitude >= 0.05 then", b)
        self.assertLess(b.index("local pushed = Vector3.new"), b.index("local okFinalHead, finalHead"))
        self.assertLess(b.index("local okFinalHead, finalHead"), b.index("passHeadWorld = torsoRot:VectorToWorldSpace(headLocal).Unit"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
