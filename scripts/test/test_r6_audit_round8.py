"""R6 rebuild audit round 8: stance writer pins the neck on every stance.

Source checks only. No Studio or Play run exists in this workspace.
"""

from __future__ import annotations

import pathlib
import re
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
STANCE = SRC / "client" / "StancePoseRunner.luau"
POSE = SRC / "shared" / "StancePose.luau"


class R6Round8Audit(unittest.TestCase):
    def setUp(self) -> None:
        self.runner = STANCE.read_text(encoding="utf-8")
        self.pose = POSE.read_text(encoding="utf-8")

    def test_every_stance_writes_neck_c0_and_identity_transform(self) -> None:
        apply = self.runner[self.runner.index("local function applyPose(entry, key, row)"):
                               self.runner.index("local function readStance(character): string")]
        self.assertNotIn("row.neckPitch ~= 0 or entry.wrote.neck", apply)
        self.assertIn("if joints.neck and base.neck then", apply)
        self.assertIn("local neckPitch = if row.neckPitch ~= 0 then math.rad(row.neckPitch) else 0", apply)
        self.assertIn("joints.neck.C0 = pivotRotate(joints.neck, base.neck, neckPitch)", apply)
        self.assertIn("joints.neck.Transform = CFrame.identity", apply)
        self.assertIn("entry.wrote.neck = true", apply)
        neck = apply[apply.index("if joints.neck and base.neck then"):]
        neck = neck[:neck.index("for _, side in ipairs")]
        neck_checked = neck.replace("if row.neckPitch ~= 0 then math.rad(row.neckPitch) else 0", "")
        neck_checked = neck_checked.replace("if row.neckPitch ~= row.neckPitch or math.abs(row.neckPitch) == math.huge then row.neckPitch = 0 end", "")
        self.assertNotIn("if row.neckPitch", neck_checked,
                         "the neck block must not skip any stance")

    def test_prone_has_zero_neck_pitch_and_crouch_keeps_its_counter_pitch(self) -> None:
        crouch = re.search(r"crouch = \{[^}]*neckPitch = (-?\d+)", self.pose)
        prone = re.search(r"prone = \{[^}]*neckPitch = (-?\d+)", self.pose)
        self.assertIsNotNone(crouch)
        self.assertIsNotNone(prone)
        self.assertGreater(int(crouch.group(1)), 0)
        self.assertEqual(0, int(prone.group(1)), "prone is the stance that previously skipped the neck")

    def test_restore_covers_neck_base_c0_and_keeps_r6_only(self) -> None:
        restore = self.runner[self.runner.index("local function restorePose(entry)"):
                              self.runner.index("local function pivotRotate")]
        self.assertIn("for key in pairs(entry.wrote) do", restore)
        self.assertIn("joint.C0 = base", restore)
        self.assertIn("joint.Transform = CFrame.identity", restore)
        self.assertIn("if entry.humanoid and entry.humanoid.Parent and entry.wroteHip then", restore)
        for gone in ("UpperTorso", "LowerTorso", "LeftUpperLeg", "RightUpperLeg", "RightHand"):
            self.assertNotIn(gone, self.runner)
        self.assertIn("humanoid.RigType ~= Enum.HumanoidRigType.R6", self.runner)


if __name__ == "__main__":
    unittest.main()
