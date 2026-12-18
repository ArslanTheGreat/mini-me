"""Pass 333 pickaxe audit (TEST ONLY): pass 332 twist/attribute audit and predicted contact pick head.

Source checks plus Python geometry only. No Studio Play ran in this chat, so rows 7 and 10
of docs/R6-ACCEPTANCE.md stay OPEN. The contact pick head numbers are a geometry prediction
from the R6 rig and the fixed pose, not proof.
"""

from __future__ import annotations

import json
import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared"
CLIP = SRC / "PickaxeClip.luau"
SWING = SRC / "PickaxeSwing.luau"
PROOF = ROOT / "captures" / "pickaxe-clip-8860" / "proof.json"
SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def mv(a, v):
    return [sum(a[i][k] * v[k] for k in range(3)) for i in range(3)]


def transpose(a):
    return [[a[j][i] for j in range(3)] for i in range(3)]


def rx(a):
    c, s = math.cos(a), math.sin(a)
    return [[1, 0, 0], [0, c, -s], [0, s, c]]


def ry(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, 0, s], [0, 1, 0], [-s, 0, c]]


def rz(a):
    c, s = math.cos(a), math.sin(a)
    return [[c, -s, 0], [s, c, 0], [0, 0, 1]]


def angles(x_deg: float, y_deg: float, z_deg: float):
    return mm(mm(rx(math.radians(x_deg)), ry(math.radians(y_deg))), rz(math.radians(z_deg)))


class PickaxePass333Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.clip_raw = CLIP.read_text(encoding="utf-8")
        self.clip = code_only(self.clip_raw)
        self.swing_raw = SWING.read_text(encoding="utf-8")
        self.swing = code_only(self.swing_raw)

    def test_new_attributes_are_set_and_cleared_on_release_and_respawn_paths(self) -> None:
        self.assertIn('character:SetAttribute("HG_SwingRootTwist", pose.twist or 0)', self.swing)
        self.assertIn('character:SetAttribute("HG_SwingElbow", pose.elbow or 0)', self.swing)
        self.assertIn('character:SetAttribute("HG_SwingWrist", pose.wrist or 0)', self.swing)
        release = self.swing[self.swing.index("function PickaxeSwing.release(character)"):
                             self.swing.index("function PickaxeSwing.attach(tool, character)")]
        for attr in ("HG_SwingRootTwist", "HG_SwingElbow", "HG_SwingWrist"):
            self.assertIn('character:SetAttribute("%s", nil)' % attr, release,
                          attr + " must be cleared on release")
        self.assertIn("state.rootJoint.C0 = state.rootBaseC0", release)
        self.assertIn("state.rootPose = nil", release)
        # Every end and reset path reaches release.
        presim = self.swing[self.swing.index("RunService.PreSimulation:Connect"):
                            self.swing.index("function PickaxeSwing.stop(")]
        self.assertIn("if state.elapsed >= PickaxeClip.LENGTH - PickaxeSwing.CLOCK_EPS then", presim)
        self.assertIn("PickaxeSwing.release(character)", presim)
        tail = self.swing[self.swing.index("local function forget(character)"):]
        self.assertIn("PickaxeSwing.release(character)", tail)
        self.assertIn("humanoid.Died:Connect(function()", tail)
        self.assertIn("character.AncestryChanged:Connect(function()", tail)
        self.assertIn("player.CharacterRemoving:Connect(function()", tail)
        self.assertIn("forget(player.Character)", tail)
        self.assertIn("forget(leaving.Character)", tail)

    def test_root_yaw_twist_is_uncapped_while_root_pitch_stays_capped_at_8(self) -> None:
        self.assertIn("PickaxeClip.ROOT_CAP_DEG = 8", self.clip)
        self.assertIn("rootPitch = math.clamp(angle(k.Waist), -PickaxeClip.ROOT_CAP_DEG, PickaxeClip.ROOT_CAP_DEG)", self.clip)
        self.assertIn("twist = angle(k.Waist)", self.clip)
        self.assertIn("twist = ra.twist + (rb.twist - ra.twist) * k", self.clip)
        self.assertIn("local function wristOf(key)", self.clip)
        self.assertIn("return PickaxeClip.WRIST_DEG[key.frame] or 0", self.clip)
        # The swing composes the separate root yaw with the capped pitch, then release restores it.
        self.assertIn("state.rootPose = CFrame.Angles(math.rad(pose.rootPitch), math.rad(pose.twist or 0), 0)", self.swing)
        self.assertIn("rootJoint.C0 = CFrame.new(rootPivot) * current.rootPose * CFrame.new(-rootPivot) * current.rootBaseC0", self.swing)
        # Clip rows 4 / 7 / 12: elbow -45/-45/-65, wrist -15/+10/+16, twist 0/+30/+30 (rows 0/20 zero).
        wrist_block = self.clip_raw[self.clip_raw.index("PickaxeClip.WRIST_DEG = {"):]
        wrist_block = wrist_block[:wrist_block.index("\n}")]
        wrists = {int(f): float(v) for f, v in re.findall(r"\[(\d+)\] = (-?\d+)", wrist_block)}
        self.assertEqual({0: 0.0, 4: -15.0, 7: 10.0, 9: 10.0, 12: 16.0, 15: 8.0, 20: 0.0}, wrists)
        strikes = self.clip[self.clip.index("PickaxeClip.STRIKES = {"):]
        stage1 = strikes[strikes.index("stage = 1"):strikes.index("stage = 2")]
        rows = {}
        for m in re.finditer(r"strikeKey\(\s*(\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*\)", stage1):
            frame, shoulder, roll, elbow, waist = (float(v) for v in m.groups())
            rows[int(frame)] = (shoulder, roll, elbow, waist)
        self.assertEqual((60.0, 0.0, -45.0, 0.0), rows[4])
        self.assertEqual((-30.0, -40.0, -45.0, 30.0), rows[7])
        self.assertEqual((-30.0, -40.0, -45.0, 30.0), rows[9])
        self.assertEqual((-30.0, 0.0, -65.0, 30.0), rows[12])
        self.assertEqual((-18.0, 0.0, -35.0, 18.0), rows[15])
        self.assertEqual((0.0, 0.0, 0.0, 0.0), rows[0])
        self.assertEqual((0.0, 0.0, 0.0, 0.0), rows[20])
        for frame, twist in ((0, 0.0), (4, 0.0), (7, 30.0), (12, 30.0), (20, 0.0)):
            self.assertEqual(twist, rows[frame][3])
            self.assertEqual(max(-8.0, min(8.0, twist)), float(max(-8, min(8, rows[frame][3]))))

    def test_predicted_contact_pick_head_position_is_the_documented_prediction(self) -> None:
        # Baseline: the one real Play contact read on 6011ff69, relative torso
        # (fwd 1.78, up 1.8054, right 1.4189), in Roblox torso-local (right, up, back=-fwd).
        old_head = [1.4189, 1.8054, -1.78]
        pivot = [1.0, 0.5, 0.0]  # stock R6 Right Shoulder C0 position in Torso space
        v_old = angles(-75.0, 0.0, 0.0)       # 6011ff69 pose: shoulder -30 + elbow -45, roll 0
        v_new = angles(-30.0, 0.0, -40.0)     # pass 332 contact: pitch -30, roll -40
        delta = mm(v_new, transpose(v_old))

        def turn(v):
            rel = [v[i] - pivot[i] for i in range(3)]
            out = mv(delta, rel)
            return [pivot[i] + out[i] for i in range(3)]

        new_torso = turn(old_head)
        # Torso-local prediction: ahead = -z.
        self.assertAlmostEqual(-0.0397, -new_torso[2], delta=0.01)
        self.assertAlmostEqual(2.0317, new_torso[1], delta=0.01)
        self.assertAlmostEqual(2.6432, new_torso[0], delta=0.01)

        # RootJoint changes yaw 0 -> +30 with the same pitch 8; torso-local point -> HRP frame.
        rp_old = angles(8.0, 0.0, 0.0)
        rp_new = angles(8.0, 30.0, 0.0)
        old_hrp = mv(rp_old, old_head)
        new_hrp = mv(rp_new, new_torso)
        self.assertAlmostEqual(0.992, -new_hrp[2], delta=0.01)   # ahead along character facing
        self.assertAlmostEqual(2.309, new_hrp[0], delta=0.01)    # right along character facing
        # Height calibrated to the old Play 4.98 above sole.
        height = 4.98 + (new_hrp[1] - old_hrp[1])
        self.assertAlmostEqual(5.136, height, delta=0.01)

        # Seam distance under the 6011ff69 standoff: root 5.62 horizontal from the seam hit
        # point, facing dot 0.93, seam 0.04 above root. The same model reads the old contact
        # as 5.47 against the Play 5.40, so apply that 0.07 correction to the new read.
        seam = [-5.62 * math.sqrt(1.0 - 0.93 ** 2), 0.04, -5.62 * 0.93]
        old_gap = math.dist(old_hrp, seam)
        new_gap = math.dist(new_hrp, seam)
        self.assertAlmostEqual(5.47, old_gap, delta=0.02)
        self.assertAlmostEqual(6.389, 5.40 + new_gap - old_gap, delta=0.02)

        # The documented comparison: worse than the old Play read and far from the clip target.
        proof = json.loads(PROOF.read_text(encoding="utf-8"))["measured"]
        self.assertEqual(4.98, proof["pick_head_height_above_planted_sole_studs"]["contact"])
        self.assertEqual(1.78, proof["pick_head_forward_of_hip_line_studs"]["contact_rel_fwd"])
        self.assertEqual(5.4, proof["contact_head_distance_from_seam_hit_point_studs"])
        self.assertEqual(0.64, proof["pick_head_height_above_planted_sole_studs"]["clip_target_contact"])
        self.assertEqual(2.87, proof["pick_head_forward_of_hip_line_studs"]["clip_target_contact"])
        self.assertIn("~5.1 studs (5.14)", (ROOT / "docs" / "PICKAXE-SWING-BLOCKER.md").read_text(encoding="utf-8"))
        self.assertIn("prediction, not proof", (ROOT / "docs" / "PICKAXE-SWING-BLOCKER.md").read_text(encoding="utf-8").lower())


if __name__ == "__main__":
    unittest.main()
