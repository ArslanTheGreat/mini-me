"""Pins the R6 rest grip orientation and the R6 shoulder writer.

Master's report: the pickaxe looks held the wrong way / resting on the shoulder at
the start and barely changes position while swinging.  This test records the two
facts that must stay fixed:

- the rest grip is on the R6 right hand, below the arm centre, with the shaft
  pointing forward and the head up (not along the shoulder);
- the swing drives the R6 `Right Shoulder` Motor6D through C0 every frame in
  PreSimulation, with contact on frame 7, and the whole pickaxe follows the hand
  through the HGGrip joint.
"""

from __future__ import annotations

import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BETA = ROOT / "projects" / "hidden-gems-beta"
SRC = BETA / "src"
PICKAXE = SRC / "shared" / "Pickaxe.luau"
SWING = SRC / "shared" / "PickaxeSwing.luau"
CLIP = SRC / "shared" / "PickaxeClip.luau"
MOVE_RUNNER = SRC / "client" / "MovePoseRunner.luau"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_comments(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def number(pattern: str, source: str, label: str) -> float:
    found = re.search(pattern, source)
    if not found:
        raise AssertionError("%s not found" % label)
    return float(found.group(1))


class PickaxeGripSwingTest(unittest.TestCase):
    def setUp(self) -> None:
        self.pickaxe_raw = text(PICKAXE)
        self.pickaxe = strip_comments(self.pickaxe_raw)
        self.swing_raw = text(SWING)
        self.swing = strip_comments(self.swing_raw)
        self.clip = strip_comments(text(CLIP))
        self.runner = strip_comments(text(MOVE_RUNNER))

    def test_r6_rest_grip_sits_in_the_hand_and_angles_forward_and_up(self) -> None:
        arm = re.search(r"local R6_ARM_SIZE = Vector3\.new\(([^)]+)\)", self.pickaxe)
        self.assertIsNotNone(arm, "R6_ARM_SIZE missing")
        arm_y = float(arm.group(1).split(",")[1])
        inset = number(r"Pickaxe\.R6_HAND_INSET = ([\d.]+)", self.pickaxe, "R6_HAND_INSET")
        self.assertAlmostEqual(-0.82, -arm_y / 2 + inset, places=6,
                               msg="R6 grip must sit at the hand near the bottom of the 1 x 2 x 1 Right Arm")
        out = math.radians(number(r"Pickaxe\.GRIP_LEAN_OUT_DEG = (\d+)", self.pickaxe, "GRIP_LEAN_OUT_DEG"))
        fwd = math.radians(number(r"Pickaxe\.GRIP_LEAN_FORWARD_DEG = (\d+)", self.pickaxe, "GRIP_LEAN_FORWARD_DEG"))
        raw = (math.sin(out), math.cos(out) * math.cos(fwd), -math.sin(fwd))
        length = math.sqrt(raw[0] ** 2 + raw[1] ** 2 + raw[2] ** 2)
        head = (raw[0] / length, raw[1] / length, raw[2] / length)
        butt = (-head[0], -head[1], -head[2])
        self.assertGreater(head[1], 0.95, "head must point up along the R6 arm")
        self.assertGreater(head[0], 0.05, "head leans slightly out to the character's right (+X)")
        self.assertLess(head[2], -0.05, "head leans slightly forward (-Z)")
        self.assertLess(head[1], -butt[1] + 0.001)
        self.assertLess(butt[1], -0.95, "butt must sit down below the fist")
        self.assertGreater(butt[2], 0.05, "butt sits back behind the grip")
        self.assertAlmostEqual(1.0, math.sqrt(head[0] ** 2 + head[1] ** 2 + head[2] ** 2), places=6)

        # The mesh head is at -X, the fist closes at +X (C1 positive), and the R6 offset is applied in C0.
        self.assertIn("local c1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", self.pickaxe)
        self.assertIn("function Pickaxe.gripOffset(hand)", self.pickaxe)
        self.assertIn('if hand and hand.Name == "Right Arm" then', self.pickaxe)
        self.assertIn("return Pickaxe.R6_HAND_OFFSET", self.pickaxe)
        self.assertIn("local c0 = CFrame.new(Pickaxe.gripOffset(hand)) * r6GripBasis()", self.pickaxe)
        self.assertIn("local c0, c1 = Pickaxe.gripFrames(handle, hand)", self.pickaxe)
        self.assertIn('local hand = character:FindFirstChild("Right Arm")', self.pickaxe)
        self.assertNotIn('"RightHand"', self.pickaxe, "R6 is the only supported rig; no R15 hand fallback")
        self.assertIn("existing.C0 = c0", self.pickaxe)
        self.assertIn("existing.C1 = c1", self.pickaxe)

    def test_hggrip_is_on_the_right_hand_and_rigid_to_the_handle(self) -> None:
        self.assertIn('joint.Name = "HGGrip"', self.pickaxe)
        self.assertIn('Instance.new("Motor6D")', self.pickaxe)
        self.assertIn("joint.Part0 = hand", self.pickaxe)
        self.assertIn("joint.Part1 = handle", self.pickaxe)
        self.assertIn('child.Name == "RightGrip"', self.pickaxe)
        # The swing writes the shoulder only; the pickaxe must follow the arm through HGGrip.
        self.assertNotIn("handle.CFrame =", self.swing)
        self.assertNotIn("HGGrip", self.swing)

    def test_r6_swing_writes_right_shoulder_c0_after_the_animator(self) -> None:
        self.assertIn("local function r6JointOf(character, name: string)", self.swing)
        self.assertIn("PickaxeClip.R6_SHOULDER", self.swing)
        self.assertIn("PickaxeSwing.RENDER_NAME = \"HG_PickaxeSwing_R6\"", self.swing)
        self.assertIn("PickaxeSwing.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 10", self.swing)
        self.assertIn("RunService:BindToRenderStep(PickaxeSwing.RENDER_NAME, PickaxeSwing.RENDER_PRIORITY", self.swing)
        self.assertIn("state.visiblePose = CFrame.Angles(math.rad(pose.pitch), 0, math.rad(pose.roll))", self.swing)
        self.assertNotIn("shoulderBase = shoulder.Transform", self.swing)
        self.assertIn("shoulderBaseC0 = if shoulder:IsA(\"Motor6D\") then shoulder.C0 else nil", self.swing)
        self.assertIn("local pivot = current.shoulderBaseC0.Position", self.swing)
        self.assertIn("live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0", self.swing)
        self.assertIn("live.Transform = CFrame.identity", self.swing)
        self.assertIn("shoulder.Transform = CFrame.identity", self.swing)
        self.assertIn("state.shoulder.C0 = state.shoulderBaseC0", self.swing)
        self.assertIn("state.shoulder.Transform = CFrame.identity", self.swing)
        self.assertNotIn("live.Transform = current.shoulderBase * current.visiblePose", self.swing)
        self.assertNotIn("poseAtJoint", self.swing)
        self.assertNotIn("state.shoulder.C0 = poseAtJoint", self.swing)
        self.assertEqual(1, self.swing.count("RunService.PreSimulation:Connect"))
        self.assertNotIn("RunService.RenderStepped:Connect", self.swing)

    def test_writer_priority_is_after_animator_and_movefeel(self) -> None:
        match = re.search(r"PickaxeSwing\.RENDER_PRIORITY = Enum\.RenderPriority\.Character\.Value \+ (\d+)", self.swing)
        self.assertIsNotNone(match, "R6 writer priority missing")
        offset = int(match.group(1))
        self.assertGreater(offset, 1, "writer must run after MoveFeel's Character + 1 render step")
        movefeel_prefix = "Enum.RenderPriority.Character.Value + 1"
        movefeel_path = ROOT / "projects" / "hidden-gems-beta" / "src" / "client" / "MoveFeel.luau"
        movefeel = strip_comments(movefeel_path.read_text(encoding="utf-8"))
        self.assertIn(movefeel_prefix, movefeel)
        self.assertIn("local rightAllowed = not carriesTool and not ikActive", movefeel)
        restore = movefeel[movefeel.index("local function restoreArms()"):movefeel.index("local function forgetCharacter()")]
        self.assertIn("if armState.wroteLeft", restore)
        self.assertIn("if armState.wroteRight", restore)
        self.assertIn("armState.wroteLeft = true", movefeel)
        self.assertIn("armState.wroteRight = true", movefeel)
        # The render callback is bound once and is the only place the visible R6 shoulder turn is written.
        self.assertIn("if not writerBound and type(RunService.BindToRenderStep) == \"function\" then", self.swing)
        self.assertIn("live.C0 = CFrame.new(pivot) * current.visiblePose * CFrame.new(-pivot) * current.shoulderBaseC0", self.swing)
        self.assertIn("live.Transform = CFrame.identity", self.swing)
        self.assertNotIn("live.Transform = current.shoulderBase * current.visiblePose", self.swing)

    def test_swing_uses_the_r6_strike_keys_and_contact_frame_seven(self) -> None:
        self.assertIn("PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", self.swing)
        self.assertIn("if state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) and not state.fired then", self.swing)
        self.assertIn("fireImpact(character, state)", self.swing)
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", self.clip)
        self.assertIn("PickaxeClip.CONTACT_TIME = 7 / 30", self.clip)
        self.assertIn("PickaxeClip.PATTERN_HOLD_FRAMES = { 0, 0, 0 }", self.clip)
        self.assertIn("PickaxeClip.PATTERN_TOTAL_FRAMES = 20", self.clip)
        self.assertIn("PickaxeClip.PATTERN_RESET_SECONDS = 1.0", self.clip)

    def test_no_second_writer_drives_the_swinging_shoulder(self) -> None:
        # MovePoseRunner writes no limb joint at all; the stock R6 clips and the swing own them.
        self.assertNotIn(".C0 =", self.runner)
        self.assertNotIn(".Transform =", self.runner)
        self.assertNotIn("joints.shoulderRight", self.runner)
        self.assertIn("turnAlign.RigidityEnabled = true", self.runner)


if __name__ == "__main__":
    unittest.main()
