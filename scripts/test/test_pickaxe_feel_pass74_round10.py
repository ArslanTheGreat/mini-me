"""Pickaxe feel pass 74 round 10: R6 joint C0 only and no handle or transform writes (TEST ONLY)."""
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
class PickaxeFeelPass74Round10Test(unittest.TestCase):
    def test_round_10_r6_c0_only(self):
        c = code(CARRY)
        for banned in (".Transform", "R15", "RightHand", "Handle.CFrame ="):
            self.assertNotIn(banned, c)
        self.assertIn("joint.C0 = st.restC0:Lerp(carryC0, eased)", c)
        self.assertIn("joint.C0 = keepWorld * joint.C0", c)
        self.assertIn("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)", c)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("if not swingingNow and st.shoulder and finiteCFrame(st.shoulderBaseC0) then", step)
        parity(self)
if __name__ == "__main__":
    unittest.main()
