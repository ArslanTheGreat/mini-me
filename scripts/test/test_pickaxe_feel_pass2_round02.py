"""Pickaxe feel pass 2 round 2: walk carries bob and sway (TEST ONLY)."""
from __future__ import annotations
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]
CARRY = ROOT / "projects/hidden-gems-beta/src/client/PickaxeCarry.luau"
def code(p): return "\n".join(l.split("--",1)[0] for l in p.read_text(encoding="utf-8").splitlines())
class Round02Walk(unittest.TestCase):
    def test_walking_adds_bob_sway_and_pace(self):
        c = code(CARRY)
        for line in ("PickaxeCarry.WALK_SPEED = 2", "PickaxeCarry.WALK_BOB = 0.035", "PickaxeCarry.WALK_SWAY = 0.028",
                     "PickaxeCarry.WALK_RATE = 9.5", "PickaxeCarry.MOTION_BLEND = 0.14"):
            self.assertIn(line, c)
        for banned in ("WalkSpeed", "MoveDirection", "Velocity", "HG_MoveState", "IsRunning", "FloorMaterial"):
            self.assertNotIn(banned, c)
        mn = c[c.index("local function motionNow"):c.index("local function feelPose")]
        self.assertIn("local planar = math.sqrt(dx * dx + dz * dz) / stepClamped", mn)
        self.assertIn("st.lastTorsoPos = pos", mn)
        self.assertIn("string.find(rawState, \"Jumping\", 1, true)", mn)
        self.assertIn("string.find(rawState, \"Freefall\", 1, true)", mn)
        self.assertIn("local walkTarget = math.clamp((speed - walkAt) / 4, 0, 1)", mn)
        self.assertIn("st.pace = smoothValue(st.pace, walkTarget, stepClamped, blend)", mn)
        feel = c[c.index("local function feelPose"):c.index("local function carryBasis")]
        self.assertIn("local walkWave = math.sin(t * walkRate)", feel)
        self.assertIn("local lift = idle + walkWave * walkBob * pace", feel)
        self.assertIn("local back = math.abs(walkWave) * walkSway * 0.4 * pace", feel)
        self.assertIn("local headBack = -walkSway * walkWave * pace", feel)
        step = c[c.index("function PickaxeCarry.step(dt)"):c.index("local bound = false")]
        self.assertIn("motionNow(st, step)", step)
        self.assertIn("character:SetAttribute(\"HG_PickCarryMotion\", motion)", step)
        self.assertIn("character:SetAttribute(\"HG_PickCarryPace\", math.floor((feel and feel.pace or 0) * 100) / 100)", step)
        self.assertIn("lastTorsoPos = nil,", c)
        cl = c[c.index("local function clearAttributes"):c.index("function PickaxeCarry.isSwinging")]
        self.assertIn("character:SetAttribute(\"HG_PickCarryMotion\", nil)", cl)
        self.assertIn("character:SetAttribute(\"HG_PickCarryPace\", nil)", cl)
if __name__ == "__main__":
    unittest.main()
