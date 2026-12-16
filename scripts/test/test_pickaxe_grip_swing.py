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
        tilt = number(r"Pickaxe\.GRIP_TILT_DEG = (-?\d+)", self.pickaxe, "GRIP_TILT_DEG")
        offset_match = re.search(r"Pickaxe\.R6_HAND_OFFSET = Vector3\.new\(([^)]+)\)", self.pickaxe)
        self.assertIsNotNone(offset_match, "R6_HAND_OFFSET missing")
        offset = [float(part) for part in offset_match.group(1).split(",")]
        self.assertEqual([0.0, -0.82, 0.0], offset,
                         "R6 grip must sit at the hand at the bottom of Right Arm, not the shoulder/arm centre")
        self.assertEqual(-45.0, tilt, "rest grip must lean 45 degrees forward off the shoulder")

        # HAND_TO_HANDLE maps the handle's +X (butt) to the arm's -Y and +Z to the arm's +Z.
        # The tilt rotates about the handle's Y (arm X), so the head (-X) points up (+Y)
        # and forward (local -Z).  Character forward is local -Z in Roblox.
        theta = math.radians(tilt)
        head = (0.0, math.cos(theta), math.sin(theta))
        butt = (0.0, -math.cos(theta), -math.sin(theta))
        self.assertGreater(head[1], 0.6, "head must point up")
        self.assertLess(head[2], -0.6, "head must point forward (-Z), off the shoulder")
        self.assertLess(butt[1], -0.6, "butt must sit down in the fist")
        self.assertGreater(butt[2], 0.6, "butt must sit back behind the grip")
        self.assertAlmostEqual(1.0, math.sqrt(head[1] ** 2 + head[2] ** 2), places=6)

        # The mesh head is at -X, the fist closes at +X (C1 positive), and the R6 offset is applied in C0.
        self.assertIn("local c1 = CFrame.new(Pickaxe.GRIP_FROM_CENTRE * size.X, 0, 0)", self.pickaxe)
        self.assertIn("function Pickaxe.gripOffset(hand)", self.pickaxe)
        self.assertIn('if hand and hand.Name == "Right Arm" then', self.pickaxe)
        self.assertIn("return Pickaxe.R6_HAND_OFFSET", self.pickaxe)
        self.assertIn("local c0 = CFrame.new(Pickaxe.gripOffset(hand)) * HAND_TO_HANDLE * CFrame.Angles(0, math.rad(Pickaxe.GRIP_TILT_DEG), 0)", self.pickaxe)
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
        self.assertIn("PickaxeClip.sampleStrikeR6(state.comboStage, state.elapsed)", self.swing)
        self.assertIn("if state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) and not state.fired then", self.swing)
        self.assertIn("fireImpact(character, state)", self.swing)
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", self.clip)
        self.assertIn("PickaxeClip.CONTACT_TIME = 7 / 30", self.clip)
        self.assertIn("PickaxeClip.COMBO_HOLD_FRAMES = { 28, 30, 32 }", self.clip)
        self.assertIn("PickaxeClip.COMBO_TOTAL_FRAMES = 150", self.clip)

    def test_no_second_writer_drives_the_swinging_shoulder(self) -> None:
        # MovePoseRunner writes no limb joint at all; the stock R6 clips and the swing own them.
        self.assertNotIn(".C0 =", self.runner)
        self.assertNotIn(".Transform =", self.runner)
        self.assertNotIn("joints.shoulderRight", self.runner)
        self.assertIn("turnAlign.RigidityEnabled = true", self.runner)


if __name__ == "__main__":
    unittest.main()
