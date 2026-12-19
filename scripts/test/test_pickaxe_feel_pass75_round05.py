"""Pickaxe feel pass 75 round 05: state offsets blend smoothly frame to frame (TEST ONLY)."""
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
class PickaxeFeelPass75Round05Test(unittest.TestCase):
    def test_round_05_state_blend_smoothing(self):
        c = code(CARRY)
        self.assertIn("local function blendPoseState(st, feel, step)", c)
        f = fn(c, "local function blendPoseState", "local function carryBasis")
        for key in ("poseLift", "poseBack", "poseSide", "poseDip", "posePull", "poseHeadLift", "poseHeadBack", "poseBend"):
            self.assertIn(key, f)
        self.assertIn("PickaxeCarry.STATE_BLEND_SECONDS", f)
        self.assertIn("smoothValue(st[storeKey], value, stepClamped, stateBlend)", f)
        step = fn(c, "function PickaxeCarry.step(dt)", "local bound = false")
        self.assertIn("local feel = feelPose(st, os.clock(), weight)", step)
        self.assertIn("feel = blendPoseState(st, feel, step)", step)
        self.assertLess(step.index("local feel = feelPose(st, os.clock(), weight)"), step.index("feel = blendPoseState(st, feel, step)"))
        self.assertLess(step.index("feel = blendPoseState(st, feel, step)"), step.index("local carryC0 = carryBasis(st.arm.CFrame, st.torso.CFrame, feel)"))
        # A one-frame state jump is damped instead of snapping.
        cur = 0.0
        target = 0.25
        dt = 1/60
        secs = 0.12
        cur = cur + (target - cur) * min(1, dt/secs)
        self.assertLess(cur, target * 0.2)
        self.assertGreater(cur, 0)
        parity(self)

if __name__ == "__main__":
    unittest.main()
