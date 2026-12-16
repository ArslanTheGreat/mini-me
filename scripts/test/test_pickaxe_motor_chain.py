"""The R6-only motor chain stub and the R6 swing keys."""

from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared"


class PickaxeMotorChainTest(unittest.TestCase):
    def setUp(self) -> None:
        self.chain = (SRC / "PickaxeMotorChain.luau").read_text(encoding="utf-8")
        self.swing = (SRC / "PickaxeSwing.luau").read_text(encoding="utf-8")
        self.clip = (SRC / "PickaxeClip.luau").read_text(encoding="utf-8")

    def test_the_chain_is_a_disabled_r6_stub(self) -> None:
        self.assertIn("PickaxeMotorChain.ENABLED = false", self.chain)
        self.assertIn("function PickaxeMotorChain.attach(character)", self.chain)
        self.assertIn('return nil, "disabled: R6 swing uses PickaxeSwing.playR6"', self.chain)
        for forbidden in ("R15", "RightElbow", "Waist", "AnimationConstraint", "constraint",
                          "LocomotionSet"):
            self.assertNotIn(forbidden, self.chain, "R6 chain stub must not carry " + forbidden)

    def test_the_stub_uses_only_r6_joints(self) -> None:
        self.assertIn('{ joint = "Right Shoulder", part = "Right Arm", parent = "Torso" }', self.chain)
        self.assertIn('{ joint = "RootJoint", part = "HumanoidRootPart", parent = "Torso" }', self.chain)
        self.assertEqual(2, self.chain.count("joint = "))

    def test_the_swing_never_loads_the_motor_chain(self) -> None:
        self.assertNotIn("PickaxeMotorChain", self.swing)
        self.assertNotIn("PickaxeIK", self.swing)
        self.assertIn("function PickaxeSwing.playR6(character, kind, onImpact)", self.swing)
        self.assertIn("local function r6JointOf(character, name: string)", self.swing)
        self.assertIn("if item.Name == name and item:IsA(\"Motor6D\") then", self.swing)
        self.assertIn("return character:FindFirstChild(\"Right Arm\")", self.swing)

    def test_the_swing_cleans_up_on_every_end(self) -> None:
        self.assertIn("humanoid.Died:Connect(function()", self.swing)
        self.assertIn("Players.PlayerRemoving:Connect(function(leaving)", self.swing)
        self.assertIn("player.CharacterRemoving:Connect(function()", self.swing)
        self.assertIn("state.shoulder.C0 = state.shoulderBaseC0", self.swing)
        self.assertIn("state.shoulder.Transform = CFrame.identity", self.swing)
        self.assertIn("active[character] = nil", self.swing)
        self.assertIn("anchors[character] = nil", self.swing)

    def test_the_r6_shoulder_is_the_only_visible_writer(self) -> None:
        self.assertIn('PickaxeSwing.RENDER_NAME = "HG_PickaxeSwing_R6"', self.swing)
        self.assertIn("PickaxeSwing.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 10", self.swing)
        self.assertIn("RunService:BindToRenderStep(PickaxeSwing.RENDER_NAME, PickaxeSwing.RENDER_PRIORITY",
                      self.swing)
        self.assertIn("live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0", self.swing)
        self.assertIn("live.Transform = CFrame.identity", self.swing)
        self.assertIn("state.visiblePose = CFrame.Angles(math.rad(pose.pitch), 0, math.rad(pose.roll))",
                      self.swing)
        self.assertEqual(1, self.swing.count("RunService.PreSimulation:Connect"))

    def test_the_swing_loop_samples_the_r6_clip(self) -> None:
        self.assertIn("PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", self.swing)
        self.assertNotIn("PickaxeClip.sampleR6(state.elapsed)", self.swing)
        self.assertNotIn("sampleInto", self.swing)
        self.assertNotIn("sampleStrikeInto", self.swing)
        self.assertIn("function PickaxeClip.sampleR6(time: number)", self.clip)
        self.assertIn("function PickaxeClip.sampleStrikeR6(stage: number, time: number)", self.clip)

    def test_the_chain_stays_off_for_the_r6_swing(self) -> None:
        self.assertIn("PickaxeMotorChain.ENABLED = false", self.chain)
        self.assertNotIn("state.chain", self.swing)
        self.assertNotIn("PickaxeMotorChain.attach", self.swing)
        self.assertIn('PickaxeClip.R6_SHOULDER = "Right Shoulder"', self.clip)
        self.assertIn('PickaxeClip.R6_ROOT = "RootJoint"', self.clip)

    def test_the_contact_and_the_length_are_unchanged(self) -> None:
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", self.clip)
        self.assertIn("PickaxeClip.CONTACT_TIME = 7 / 30", self.clip)
        self.assertIn("PickaxeClip.LENGTH_FRAMES = 20", self.clip)
        self.assertIn("PickaxeClip.LENGTH = 20 / 30", self.clip)

    def test_the_keys_are_the_measured_ones(self) -> None:
        self.assertIn("{ frame = 4, RightShoulder = 60, RightShoulderRoll = 0, RightElbow = -45, Waist = 0 }",
                      self.clip)
        self.assertIn("{ frame = 7, RightShoulder = -30, RightShoulderRoll = -40, RightElbow = -45, Waist = 30 }",
                      self.clip)
        self.assertIn("{ frame = 12, RightShoulder = -30, RightShoulderRoll = 0, RightElbow = -65, Waist = 30 }",
                      self.clip)


if __name__ == "__main__":
    unittest.main()
