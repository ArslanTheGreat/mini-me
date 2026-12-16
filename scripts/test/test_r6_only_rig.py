"""R6-only rig guard: the pickaxe swing and stance pose support only the stock R6 rig.

The place loads a stock R6 body with the player's own look (BlockyBody swaps any loaded R15
body for R6), so the stance and swing scripts must keep no R15 route or R15 joint names.
Source-level checks only; no Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SWING = SRC / "shared" / "PickaxeSwing.luau"
CLIP = SRC / "shared" / "PickaxeClip.luau"
STANCE = SRC / "client" / "StancePoseRunner.luau"
STANCE_POSE = SRC / "shared" / "StancePose.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class R6OnlyRigTest(unittest.TestCase):
    def test_swing_has_no_r15_route_and_keeps_r6(self) -> None:
        swing = read(SWING)
        for forbidden in ("R15", "r15", "playR15", "R15_WRITER", "R15_JOINTS",
                          "RightElbow", "Waist", "AnimationConstraint", "RightHand",
                          "sampleInto", "sampleStrikeInto", "sampleKeysInto"):
            self.assertNotIn(forbidden, swing, forbidden)
        for phrase in (
            "local function r6JointOf(character, name: string)",
            "PickaxeClip.R6_SHOULDER",
            'PickaxeSwing.RENDER_NAME = "HG_PickaxeSwing_R6"',
            "local function handOf(character)",
            'return character:FindFirstChild("Right Arm")',
            "function PickaxeSwing.playR6(character, kind, onImpact)",
            "PickaxeClip.sampleStrikeR6(state.comboStage, state.elapsed)",
            "PickaxeClip.sampleR6(state.elapsed)",
            'character:SetAttribute("HG_SwingRig", "R6")',
            "if not writerBound and type(RunService.BindToRenderStep) == \"function\" then",
            "live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0",
            "return PickaxeSwing.playR6(character, kind, onImpact)",
        ):
            self.assertIn(phrase, swing, phrase)
        self.assertEqual(1, swing.count("RunService.PreSimulation:Connect"))

    def test_clip_has_r6_sampling_only(self) -> None:
        clip = read(CLIP)
        for forbidden in ("R15", "sampleInto", "sampleStrikeInto", "sampleKeysInto",
                          "PickaxeClip.JOINTS", "PickaxeClip.poseAt", "shoulderFrame("):
            self.assertNotIn(forbidden, clip, forbidden)
        for phrase in (
            "function PickaxeClip.sampleR6(time: number)",
            "function PickaxeClip.sampleStrikeR6(stage: number, time: number)",
            "PickaxeClip.R6_SHOULDER = \"Right Shoulder\"",
            "PickaxeClip.R6_ROOT = \"RootJoint\"",
            "{ frame = 7, RightShoulder = -30, RightShoulderRoll = -40, RightElbow = -45, Waist = 30 }",
        ):
            self.assertIn(phrase, clip, phrase)

    def test_stance_accepts_only_r6_and_keeps_exact_restore(self) -> None:
        for path in (STANCE, STANCE_POSE):
            text = read(path)
            for forbidden in ("R15", "r15", "JOINT_KEYS_R15", "rigOf("):
                self.assertNotIn(forbidden, text, f"{path.name}: {forbidden}")
        stance = read(STANCE)
        for phrase in (
            "if not humanoid or humanoid.RigType ~= Enum.HumanoidRigType.R6 then",
            "local joints = findJoints(character)",
            "RootJoint = \"root\"",
            "[\"Left Hip\"] = \"leftHip\"",
            "[\"Right Hip\"] = \"rightHip\"",
            "joints.root.C0 = pivotRotate(joints.root, base.root, -math.rad(row.torsoPitch))",
            "joint.C0 = pivotRotate(joint, jointBase, math.rad(row.hipBend))",
            "entry.humanoid.HipHeight = entry.baseHipHeight",
            "joint.C0 = base",
            'character:SetAttribute("HG_StancePoseRig", "R6")',
        ):
            self.assertIn(phrase, stance, phrase)
        self.assertNotIn("JOINT_KEYS_R15", stance)

    def test_grip_legacy_swing_and_movement_have_no_r15_path(self) -> None:
        shared = SRC / "shared"
        client = SRC / "client"
        files = {
            shared / "Pickaxe.luau": ("Right Arm", "Pickaxe.R6_HAND_OFFSET"),
            shared / "PickaxeMotorChain.luau": ("PickaxeMotorChain.ENABLED = false", "Right Shoulder"),
            shared / "PickaxeIK.luau": ("PickaxeIK.ENABLED = false", "Right Arm"),
            shared / "RigPart.luau": ("Right Shoulder", "Motor6D"),
            client / "MovePoseRunner.luau": ('local _animate = character:FindFirstChild("Animate")',
                                              "turnAlign.RigidityEnabled = true"),
        }
        forbidden = ("R15", "r15", "RightHand", "RightUpperArm", "RightLowerArm",
                     "LeftUpperArm", "LowerTorso", "UpperTorso", "AnimationConstraint")
        for path, phrases in files.items():
            text = read(path)
            for phrase in phrases:
                self.assertIn(phrase, text, f"{path.name}: {phrase}")
            for bad in forbidden:
                self.assertNotIn(bad, text, f"{path.name}: {bad}")
        pickaxe = read(shared / "Pickaxe.luau")
        self.assertIn('local hand = character:FindFirstChild("Right Arm")', pickaxe)
        self.assertIn('if hand and hand.Name == "Right Arm" then', pickaxe)
        runner = read(client / "MovePoseRunner.luau")
        self.assertNotIn('elseif item:IsA("AnimationConstraint")', runner)
        mine_life = read(SRC / "server" / "MineLife.luau")
        self.assertIn('ch:FindFirstChild("Right Arm")', mine_life)
        self.assertNotIn('FindFirstChild("RightHand")', mine_life)


if __name__ == "__main__":
    unittest.main()
