"""Pins the upright R6 pickaxe grip: handle along the arm with the accepted bf3381e basis (0 out, 45 forward).

Source checks plus Python geometry only. The PC Play report reads the standing head at 43.7 degrees off
vertical; the source basis computes 45 degrees. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared"
PICKAXE = SRC / "Pickaxe.luau"
SWING = SRC / "PickaxeSwing.luau"
CLIP = SRC / "PickaxeClip.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def num(pattern: str, text: str, label: str) -> float:
    found = re.search(pattern, text)
    if not found:
        raise AssertionError(label + " missing")
    return float(found.group(1))


class UprightR6Grip(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = PICKAXE.read_text(encoding="utf-8")
        self.code = code_only(self.raw)
        self.swing = code_only(SWING.read_text(encoding="utf-8"))
        self.clip = code_only(CLIP.read_text(encoding="utf-8"))

    def test_grip_is_built_from_the_r6_right_arm_size_and_axes(self) -> None:
        arm = re.search(r"local R6_ARM_SIZE = Vector3\.new\(([^)]+)\)", self.code)
        self.assertIsNotNone(arm, "R6_ARM_SIZE missing")
        self.assertEqual([1.0, 2.0, 1.0], [float(v) for v in arm.group(1).split(",")])
        self.assertIn("Pickaxe.R6_HAND_OFFSET = Vector3.new(0, -R6_ARM_SIZE.Y / 2 + Pickaxe.R6_HAND_INSET, 0)", self.code)
        self.assertIn("local function r6GripBasis(): CFrame", self.code)
        self.assertIn("Pickaxe.GRIP_LEAN_OUT_DEG = 0", self.code)
        self.assertIn("Pickaxe.GRIP_LEAN_FORWARD_DEG = 45", self.code)
        self.assertIn("local headAxis = Vector3.new(math.sin(out), math.cos(out) * math.cos(forward), -math.sin(forward)).Unit", self.code)
        self.assertIn("local buttAxis = -headAxis", self.code)
        self.assertIn("local tipsAxis = (Vector3.new(0, 0, 1) - headAxis * headAxis.Z).Unit", self.code)
        self.assertIn("local acrossAxis = tipsAxis:Cross(buttAxis)", self.code)
        self.assertIn("CFrame.fromMatrix(Vector3.zero, buttAxis, acrossAxis, tipsAxis)", self.code)
        self.assertIn("local c0 = CFrame.new(Pickaxe.gripOffset(hand)) * r6GripBasis()", self.code)
        for old in ("HAND_TO_HANDLE", "GRIP_TILT_DEG", "1280", "RightHand"):
            self.assertNotIn(old, self.code, old + " is the old R15 grip and must stay gone")

    def test_handle_is_upright_with_head_above_fist_and_butt_below(self) -> None:
        out = num(r"Pickaxe\.GRIP_LEAN_OUT_DEG = (-?\d+)", self.code, "out lean")
        fwd = num(r"Pickaxe\.GRIP_LEAN_FORWARD_DEG = (-?\d+)", self.code, "forward lean")
        self.assertEqual(0.0, out, "the accepted bf3381e basis leans 0 degrees out")
        self.assertEqual(45.0, fwd, "the accepted bf3381e basis leans 45 degrees forward")
        out_rad = math.radians(out)
        fwd_rad = math.radians(fwd)
        raw = (math.sin(out_rad), math.cos(out_rad) * math.cos(fwd_rad), -math.sin(fwd_rad))
        length = math.sqrt(raw[0] ** 2 + raw[1] ** 2 + raw[2] ** 2)
        head = (raw[0] / length, raw[1] / length, raw[2] / length)
        butt = (-head[0], -head[1], -head[2])
        # The arm's local +Y is up, +X is out to the right, -Z is forward.
        off_vertical = math.degrees(math.acos(max(-1.0, min(1.0, head[1]))))
        self.assertAlmostEqual(44.0, off_vertical, delta=2.0,
                               msg="standing head is up over the shoulder about 44 degrees off vertical (PC Play 43.7)")
        self.assertLess(abs(head[0]), 0.01, "the 0-degree out lean puts the head over the shoulder, not out to the side")
        self.assertGreater(head[1], 0.65, "the head is up above the fist")
        self.assertLess(head[2], -0.65, "the head sits forward (-Z) in front of the hand")
        self.assertLess(butt[1], -0.65, "the butt of the handle sits below the hand")
        self.assertGreater(butt[2], 0.65, "the butt sits back behind the grip")
        self.assertLess(abs(butt[1] + head[1]), 1e-9)
        self.assertLess(abs(butt[2] + head[2]), 1e-9)
        # Right-handed handle basis: butt x across = tips, and the tips stay horizontal fore-aft.
        tips_len = math.sqrt(1 - head[2] ** 2)
        tips_raw = (-head[0] * head[2], -head[1] * head[2], 1.0 - head[2] ** 2)
        tips = (tips_raw[0] / tips_len, tips_raw[1] / tips_len, tips_raw[2] / tips_len)
        across = (tips[1] * butt[2] - tips[2] * butt[1],
                  tips[2] * butt[0] - tips[0] * butt[2],
                  tips[0] * butt[1] - tips[1] * butt[0])
        cross = (butt[1] * across[2] - butt[2] * across[1],
                 butt[2] * across[0] - butt[0] * across[2],
                 butt[0] * across[1] - butt[1] * across[0])
        for a, b in zip(cross, tips):
            self.assertAlmostEqual(b, a, places=6, msg="basis must stay right-handed and upright")
        # Fist closes at +X near the butt; the head is ~2.1 studs above and the butt ~0.3 below the fist.
        grip = 0.3833 * 3.3
        head_above = (grip + 1.65) * head[1]
        butt_below = (1.65 - grip) * -butt[1]
        self.assertGreater(head_above, 1.9)
        self.assertGreater(butt_below, 0.2)
        self.assertLess(butt_below, 0.4)

    def test_swing_uses_that_grip_with_three_strikes_contact_frame_7_and_no_trail(self) -> None:
        self.assertIn("PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", self.swing)
        self.assertIn("PickaxeSwing.CONTACT_FRAME = PickaxeClip.CONTACT_FRAME", self.swing)
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", self.clip)
        self.assertIn("PickaxeClip.PATTERN_COUNT = 3", self.clip)
        self.assertIn("PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }", self.clip)
        for gone in ("Trail", "SwingTrail", "Aura", "RightHand", "UpperTorso"):
            self.assertNotIn(gone, self.code, gone + " must not return")
        self.assertNotIn("handle.CFrame =", self.swing, "the swing moves the arm, not the handle")
        self.assertNotIn("HGGrip", self.swing, "the swing keeps using HGGrip through the R6 arm")


if __name__ == "__main__":
    unittest.main()
