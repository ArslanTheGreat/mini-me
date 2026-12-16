"""Round 16-20 build guard: pickaxe swing and stance pose work on both R6 and R15 rigs.

The place loads some players on R15 while the R6 work is kept, so both routes must stay.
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


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class R15RigSupportTest(unittest.TestCase):
    def test_swing_has_an_r15_route_beside_the_r6_route(self) -> None:
        swing = read(SWING)
        for phrase in (
            'PickaxeSwing.R15_WRITER = "R15 RightShoulder, RightElbow and Waist Transforms in BindToRenderStep after Animator"',
            'PickaxeSwing.R15_JOINTS = { "RightShoulder", "RightElbow", "Waist" }',
            "local function r15JointsOf(character)",
            "function PickaxeSwing.playR15(character, kind, onImpact)",
            'source = "code keys on R15 joints, 20 frames at 30 fps"',
            'character:SetAttribute("HG_SwingRig", "R15")',
            "elseif current.r15 and current.visiblePose then",
            "if state.r15 then",
            "PickaxeClip.sampleStrikeInto(state.comboStage, state.elapsed, pose)",
            "PickaxeClip.sampleInto(state.elapsed, pose)",
            'character:SetAttribute("HG_SwingRig", "R6")',
            "hum.RigType == Enum.HumanoidRigType.R15",
            "if r15 then\n\t\treturn PickaxeSwing.playR15(character, kind, onImpact)\n\tend\n\treturn PickaxeSwing.playR6(character, kind, onImpact)",
        ):
            self.assertIn(phrase, swing, phrase)
        # R6 route untouched: shoulder, combo R6 sample, writer name and writer priority.
        for phrase in (
            "function PickaxeSwing.playR6(character, kind, onImpact)",
            "PickaxeClip.R6_SHOULDER",
            "PickaxeClip.sampleStrikeR6(state.comboStage, state.elapsed)",
            'PickaxeSwing.RENDER_NAME = "HG_PickaxeSwing_R6"',
            "if not writerBound and type(RunService.BindToRenderStep) == \"function\" then",
            "live.Transform = current.shoulderBase * current.visiblePose",
        ):
            self.assertIn(phrase, swing, phrase)
        # Release restores R15 joint transforms too.
        release = swing[swing.index("function PickaxeSwing.release(character)"):swing.index("function PickaxeSwing.attach")]
        self.assertIn("if state and state.r15 then", release)
        self.assertIn("joint.Transform = base", release)
        self.assertEqual(1, swing.count("RunService.PreSimulation:Connect"))

    def test_clip_samples_r15_combo_strikes(self) -> None:
        clip = read(CLIP)
        self.assertIn("local function sampleKeysInto(keys, time: number, out)", clip)
        self.assertIn("function PickaxeClip.sampleInto(time: number, out)\n\treturn sampleKeysInto(PickaxeClip.KEYS, time, out)", clip)
        self.assertIn("function PickaxeClip.sampleStrikeInto(stage: number, time: number, out)", clip)
        self.assertIn("local row = PickaxeClip.strike(stage)\n\treturn sampleKeysInto(row.keys, time, out)", clip)
        # Base R6 sampler and its five keys remain.
        self.assertIn("function PickaxeClip.sampleR6(time: number)", clip)
        self.assertIn("function PickaxeClip.sampleStrikeR6(stage: number, time: number)", clip)
        self.assertIn("{ frame = 7, RightShoulder = -30, RightShoulderRoll = -40, RightElbow = -45, Waist = 30 }", clip)

    def test_stance_accepts_r15_and_keeps_r6(self) -> None:
        stance = read(STANCE)
        for phrase in (
            "local JOINT_KEYS_R15 = {",
            'Root = "root"',
            'Waist = "waist"',
            'LeftHip = "leftHip"',
            'RightHip = "rightHip"',
            "local function rigOf(humanoid): string",
            "if humanoid.RigType ~= Enum.HumanoidRigType.R6 then\n\t\treturn \"R15\"\n\tend\n\treturn \"R6\"",
            "local joints = findJoints(character, if rig == \"R15\" then JOINT_KEYS_R15 else JOINT_KEYS)",
            'character:SetAttribute("HG_StancePoseRig", entry.rig or "R6")',
            "local signature = string.format(\"%s|%s|%.3f\", entry.rig or \"R6\", key, currentHip)",
        ):
            self.assertIn(phrase, stance, phrase)
        # The old R15 rejection is gone; R6 exact restore lines remain.
        self.assertNotIn("if not humanoid or humanoid.RigType ~= Enum.HumanoidRigType.R6 then\n\t\treturn nil\n\tend", stance)
        for phrase in (
            "RootJoint = \"root\"",
            '["Left Hip"] = "leftHip"',
            '["Right Hip"] = "rightHip"',
            "joints.root.C0 = pivotRotate(joints.root, base.root, -math.rad(row.torsoPitch))",
            "joint.C0 = pivotRotate(joint, jointBase, math.rad(row.hipBend))",
            "entry.humanoid.HipHeight = entry.baseHipHeight",
            "joint.C0 = base",
        ):
            self.assertIn(phrase, stance, phrase)


if __name__ == "__main__":
    unittest.main()
