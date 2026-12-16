"""Pins the R6 rest grip orientation, the contact head angle and the R6 shoulder writer.

This test records the facts that must stay fixed:

- the rest grip is on the R6 right hand, below the arm centre, with the 0-degree out
  and 45-degree forward basis copied from the accepted bf3381e basis: the head sits
  up over the shoulder about 44 degrees off vertical in Play (43.7 measured; 45 from
  the basis), with the head forward and the butt back below the fist;
- the first swing contact (stage 1, frame 7) carries the wide pickaxe head up-forward
  about 25 degrees off vertical (24.6 measured in Play; the 0/45 basis at the contact
  pose is about 30 degrees);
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
        out_deg = number(r"Pickaxe\.GRIP_LEAN_OUT_DEG = (-?\d+)", self.pickaxe, "GRIP_LEAN_OUT_DEG")
        fwd_deg = number(r"Pickaxe\.GRIP_LEAN_FORWARD_DEG = (-?\d+)", self.pickaxe, "GRIP_LEAN_FORWARD_DEG")
        self.assertEqual(0.0, out_deg, "the accepted bf3381e basis leans 0 degrees out")
        self.assertEqual(45.0, fwd_deg, "the accepted bf3381e basis leans 45 degrees forward")
        out = math.radians(out_deg)
        fwd = math.radians(fwd_deg)
        raw = (math.sin(out), math.cos(out) * math.cos(fwd), -math.sin(fwd))
        length = math.sqrt(raw[0] ** 2 + raw[1] ** 2 + raw[2] ** 2)
        head = (raw[0] / length, raw[1] / length, raw[2] / length)
        butt = (-head[0], -head[1], -head[2])
        off_vertical = math.degrees(math.acos(max(-1.0, min(1.0, head[1]))))
        self.assertAlmostEqual(44.0, off_vertical, delta=2.0,
                               msg="standing head sits up over the shoulder about 44 degrees off vertical (PC Play 43.7)")
        self.assertLess(abs(head[0]), 0.01, "the 0-degree out lean keeps the head over the shoulder, not out to the side")
        self.assertGreater(head[1], 0.65, "head must point up along the R6 arm")
        self.assertLess(head[2], -0.65, "head points forward (-Z) off the shoulder")
        self.assertLess(head[1], -butt[1] + 0.001)
        self.assertLess(butt[1], -0.65, "butt must sit down below the fist")
        self.assertGreater(butt[2], 0.65, "butt sits back behind the grip")
        self.assertAlmostEqual(1.0, math.sqrt(head[0] ** 2 + head[1] ** 2 + head[2] ** 2), places=6)
        self.assertIn("local function r6GripBasis(): CFrame", self.pickaxe)
        self.assertIn("Pickaxe.GRIP_LEAN_OUT_DEG = 0", self.pickaxe)
        self.assertIn("Pickaxe.GRIP_LEAN_FORWARD_DEG = 45", self.pickaxe)
        self.assertIn("local headAxis = Vector3.new(math.sin(out), math.cos(out) * math.cos(forward), -math.sin(forward)).Unit", self.pickaxe)
        self.assertIn("local tipsAxis = (Vector3.new(0, 0, 1) - headAxis * headAxis.Z).Unit", self.pickaxe)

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

        # First swing contact: stage 1 (straight down) key on contact frame 7, through the same
        # R6 shoulder pose the writer applies before the Animator: CFrame.Angles(pitch, 0, roll).
        strikes = self.clip[self.clip.index("PickaxeClip.STRIKES = {"):]
        stage1 = strikes[strikes.index("stage = 1"):]
        self.assertIn('id = "down"', stage1[:200])
        self.assertIn("contactFrame = 7", stage1[:400])
        row = re.search(r"strikeKey\(\s*7\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*\)", stage1)
        self.assertIsNotNone(row, "stage 1 frame 7 contact row missing")
        shoulder, roll, elbow, _waist = [float(v) for v in row.groups()]
        cap = number(r"PickaxeClip\.PITCH_CAP_DEG = (\d+)", self.clip, "PITCH_CAP_DEG")
        pitch = max(-cap, min(cap, shoulder + elbow))

        out_deg = number(r"Pickaxe\.GRIP_LEAN_OUT_DEG = (-?\d+)", self.pickaxe, "GRIP_LEAN_OUT_DEG")
        fwd_deg = number(r"Pickaxe\.GRIP_LEAN_FORWARD_DEG = (-?\d+)", self.pickaxe, "GRIP_LEAN_FORWARD_DEG")
        self.assertEqual(0.0, out_deg)
        self.assertEqual(45.0, fwd_deg)
        out_rad, fwd_rad = math.radians(out_deg), math.radians(fwd_deg)
        hx, hy, hz = math.sin(out_rad), math.cos(out_rad) * math.cos(fwd_rad), -math.sin(fwd_rad)
        hl = math.sqrt(hx * hx + hy * hy + hz * hz)
        hx, hy, hz = hx / hl, hy / hl, hz / hl
        # The wide pickaxe head lies along tipsAxis; rotating that head line by the stage 1 contact
        # shoulder pose must leave it up-forward and about 25 degrees off vertical (PC Play 24.6).
        tx, ty, tz = -hx * hz, -hy * hz, 1.0 - hz * hz
        tl = math.sqrt(tx * tx + ty * ty + tz * tz)
        tx, ty, tz = tx / tl, ty / tl, tz / tl
        pr, rr = math.radians(pitch), math.radians(roll)
        cp, sp, cr, sr = math.cos(pr), math.sin(pr), math.cos(rr), math.sin(rr)
        # CFrame.Angles(pitch, 0, roll) = Rx(pitch) * Rz(roll): roll first on the vector, then pitch.
        x1 = tx * cr - ty * sr
        y1 = tx * sr + ty * cr
        z1 = tz
        x2 = x1
        y2 = y1 * cp - z1 * sp
        z2 = y1 * sp + z1 * cp
        self.assertAlmostEqual(1.0, math.sqrt(x2 * x2 + y2 * y2 + z2 * z2), places=6)
        off_vertical = math.degrees(math.acos(max(-1.0, min(1.0, y2))))
        self.assertGreater(y2, 0.8, "first contact head must stay up (+Y)")
        self.assertLess(z2, -0.4, "first contact head must point forward (-Z)")
        self.assertAlmostEqual(25.0, off_vertical, delta=6.0,
                               msg="first contact head sits up-forward about 25 degrees off vertical (PC Play 24.6; 0/45 geometry about 30)")

    def test_no_second_writer_drives_the_swinging_shoulder(self) -> None:
        # MovePoseRunner writes no limb joint at all; the stock R6 clips and the swing own them.
        self.assertNotIn(".C0 =", self.runner)
        self.assertNotIn(".Transform =", self.runner)
        self.assertNotIn("joints.shoulderRight", self.runner)
        self.assertIn("turnAlign.RigidityEnabled = true", self.runner)


if __name__ == "__main__":
    unittest.main()
