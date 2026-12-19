"""Pickaxe feel pass 76 round 19: pass 76 ready print and R6 contract (TEST ONLY)."""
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
class PickaxeFeelPass76Round19Test(unittest.TestCase):
    def test_round_19_ready_and_r6(self):
        c = code(CARRY)
        raw = CARRY.read_text(encoding="utf-8")
        self.assertIn("PickaxeCarry.FEEL_PASS_76 = 76", c)
        self.assertIn("[Carry] feel pass 76 ready:", raw)
        self.assertIn("[Carry] feel pass 75 ready:", raw)
        self.assertLess(raw.index("[Carry] feel pass 75 ready:"), raw.index("[Carry] feel pass 76 ready:"))
        self.assertNotIn(".Transform", c)
        self.assertNotIn("R15", c)
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", c)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)", c)
        self.assertIn("handleCF = CFrame.fromMatrix(passGripWorld + passHeadWorld * passC1X, passButt, passAcross, passTips)", c)
        parity(self)
if __name__ == "__main__":
    unittest.main()
