"""Pickaxe feel pass 74 round 03: shoulder write keeps the idle handle world pose (TEST ONLY)."""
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
class PickaxeFeelPass74Round03Test(unittest.TestCase):
    def test_round_03_keep_world_fix_after_shoulder(self):
        c = code(CARRY)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        for s in (
            "local predictedArm = st.torso.CFrame * st.shoulder.C0 * st.shoulder.C1:Inverse()",
            "local keepWorld = predictedArm:Inverse() * st.arm.CFrame",
            "joint.C0 = keepWorld * joint.C0",
        ):
            self.assertIn(s, step)
        self.assertLess(step.index("joint.C0 = st.restC0:Lerp(carryC0, eased)"), step.index("local predictedArm"))
        self.assertLess(step.index("st.shoulder.C0 = st.shoulderBaseC0:Lerp(shoulderTarget, eased)"), step.index("local predictedArm"))
        self.assertLess(step.index("joint.C0 = keepWorld * joint.C0"), step.index("local pose = if weight <= 0"))
        parity(self)
if __name__ == "__main__":
    unittest.main()
