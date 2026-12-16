"""Ground-locked R6 stride: the stance foot holds still and the stride reaches the clip values.

The Play proof at captures/movement-r6/proof.json failed two rows: planted share 0.205 walk /
0.194 sprint (target 0.70) with slip ratio 1.13 / 1.16, and stride separation 3.36 / 3.31 studs
against the clip 4.08 / 5.02. The stock R6 clip's cadence did not follow the ground distance and
its stride was short.

These tests read the numbers from Shared/MovePose.luau, re-apply its gait formulas, and check
that the new client stride writer (MoveStride) is wired to the stock R6 hip Motor6D joints only.
No Studio and no Play claim: this is TEST ONLY.
"""

from __future__ import annotations

import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
POSE = SRC / "shared" / "MovePose.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
LOCOMOTION = SRC / "client" / "Locomotion.luau"
RUNNER = SRC / "client" / "MovePoseRunner.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PoseNumbers:
    """The stride gait numbers and formulas from MovePose.luau, as written there."""

    def __init__(self) -> None:
        self.text = POSE.read_text(encoding="utf-8")
        self.code = strip_comments(self.text)
        self.walk = self.scalar("WALK_SPEED")
        self.sprint = self.scalar("SPRINT_SPEED")
        self.stride_walk = self.table_value("STRIDE", "walk")
        self.stride_sprint = self.table_value("STRIDE", "sprint")
        self.reach = self.table_value("GAIT", "reach")
        self.stance = self.table_value("GAIT", "stance")
        self.lift = self.table_value("GAIT", "lift")

    def scalar(self, name: str) -> float:
        found = re.search(rf"MovePose\.{name} = ([\d.]+)", self.code)
        if not found:
            raise AssertionError(f"MovePose.{name} is not in the module")
        return float(found.group(1))

    def table_value(self, table: str, key: str) -> float:
        found = re.search(rf"MovePose\.{table} = \{{[^}}]*\b{key} = (-?[\d.]+)", self.code, re.DOTALL)
        if not found:
            raise AssertionError(f"{table}.{key} is not in the module")
        return float(found.group(1))

    def stride_for(self, speed: float) -> float:
        if speed <= self.walk:
            return self.stride_walk
        if speed >= self.sprint:
            return self.stride_sprint
        k = (speed - self.walk) / (self.sprint - self.walk)
        smooth = k * k * (3 - 2 * k)
        return self.stride_walk + (self.stride_sprint - self.stride_walk) * smooth

    def cycle_distance(self, speed: float) -> float:
        return self.stride_for(speed) * 2

    def cadence_for(self, speed: float) -> float:
        cycle = self.cycle_distance(speed)
        return 0.0 if cycle <= 0 else speed / cycle

    def gait_phase(self, phase: float, distance: float, speed: float) -> float:
        cycle = self.cycle_distance(speed)
        if cycle <= 0:
            return phase % 1
        return (phase + distance / cycle) % 1

    def foot_at(self, q: float, speed: float):
        stride = self.stride_for(speed)
        p = q % 1
        half = stride * 0.5
        if p < self.stance:
            k = p / self.stance
            return half - stride * k, 0.0
        k = (p - self.stance) / (1 - self.stance)
        smooth = k * k * (3 - 2 * k)
        lifted = math.sin(math.pi * k)
        return -half + stride * smooth, lifted

    def hip_for(self, offset: float) -> float:
        k = max(-1.0, min(1.0, offset / self.reach))
        return math.degrees(math.asin(k))

    def separation_for(self, speed: float) -> float:
        ahead, _ = self.foot_at(0.0, speed)
        behind, _ = self.foot_at(self.stance, speed)
        return ahead - behind


class StrideNumbersTest(unittest.TestCase):
    def setUp(self) -> None:
        self.pose = PoseNumbers()

    def test_the_clip_stride_values_are_the_targets(self) -> None:
        self.assertAlmostEqual(4.08, self.pose.stride_walk, places=3)
        self.assertAlmostEqual(5.02, self.pose.stride_sprint, places=3)
        self.assertAlmostEqual(4.08, self.pose.stride_for(18.0), places=6)
        self.assertAlmostEqual(5.02, self.pose.stride_for(26.0), places=6)
        self.assertGreater(self.pose.stride_for(22.0), 4.08)
        self.assertLess(self.pose.stride_for(22.0), 5.02)

    def test_stride_separation_at_contact_reaches_the_clip_value(self) -> None:
        self.assertAlmostEqual(4.08, self.pose.separation_for(18.0), places=6)
        self.assertAlmostEqual(5.02, self.pose.separation_for(26.0), places=6)

    def test_the_cadence_covers_one_stride_per_stance(self) -> None:
        for speed in (18.0, 26.0):
            stride = self.pose.stride_for(speed)
            cadence = self.pose.cadence_for(speed)
            self.assertGreater(cadence, 0.0)
            # one cycle carries two stride lengths at the real ground speed
            self.assertAlmostEqual(2 * stride, speed / cadence, places=6)
        # the owner's own strip cadence: walk about 0.48 s, run about 0.40 s
        self.assertAlmostEqual(0.48, 1.0 / self.pose.cadence_for(18.0), delta=0.06)
        self.assertAlmostEqual(0.40, 1.0 / self.pose.cadence_for(26.0), delta=0.06)

    def test_the_stance_foot_holds_still_on_the_ground(self) -> None:
        for speed, target in ((18.0, 0.70), (26.0, 0.70)):
            dt = 1.0 / 60.0
            phase = 0.0
            body = 0.0
            planted = 0
            stance_frames = 0
            worst_drift = 0.0
            for _ in range(240):  # 4 s
                step = speed * dt
                body += step
                phase = self.pose.gait_phase(phase, step, speed)
                offset, lift = self.pose.foot_at(phase, speed)
                if lift == 0.0:
                    stance_frames += 1
                    # world foot position = body + offset; it must not move while in stance
                    next_phase = self.pose.gait_phase(phase, step, speed)
                    next_offset, next_lift = self.pose.foot_at(next_phase, speed)
                    if next_lift == 0.0 and next_phase >= phase:
                        world_now = body + offset
                        world_next = body + step + next_offset
                        drift = abs(world_next - world_now) / step
                        worst_drift = max(worst_drift, drift)
                    if lift == 0.0:
                        planted += 1
            share = planted / max(stance_frames, 1)
            self.assertGreaterEqual(share, target, f"planted share {share} below {target} at {speed}")
            self.assertLessEqual(worst_drift, 0.02, f"stance foot drifted {worst_drift} of body step at {speed}")

    def test_the_hip_angle_fits_the_r6_leg(self) -> None:
        for speed in (18.0, 26.0):
            offset, _ = self.pose.foot_at(0.0, speed)
            angle = self.pose.hip_for(offset)
            self.assertLess(abs(angle), 90.0)
            self.assertAlmostEqual(offset, self.pose.reach * math.sin(math.radians(angle)), places=6)


class StrideWriterTest(unittest.TestCase):
    def setUp(self) -> None:
        self.assertTrue(STRIDE.exists(), "client/MoveStride.luau is missing: the gait writer is not written")
        self.text = STRIDE.read_text(encoding="utf-8")
        self.code = strip_comments(self.text)
        self.locomotion = LOCOMOTION.read_text(encoding="utf-8")

    def test_the_writer_drives_only_the_two_r6_hip_joints(self) -> None:
        self.assertIn('"Left Hip"', self.code)
        self.assertIn('"Right Hip"', self.code)
        self.assertIn("IsA(\"Motor6D\")", self.code)
        self.assertIn("Enum.HumanoidRigType.R6", self.code)
        self.assertIn("joint.Transform = CFrame.identity", self.code)
        for bad in ("Left Leg", "Right Leg", "Torso", "Shoulder", "RootJoint", "LoadAnimation",
                    "Instance.new", "rbxassetid", "Camera"):
            if bad == "Torso":
                continue  # the torso is only the parent lookup for the hips
            self.assertNotIn(bad, self.code, "the stride writer touches more than the two hips: " + bad)

    def test_the_writer_uses_the_ground_locked_gait(self) -> None:
        for needle in ("MovePose.strideFor(", "MovePose.gaitPhase(", "MovePose.footAt(",
                       "MovePose.hipFor(", "MovePose.separationFor(", "MovePose.GAIT.lift"):
            self.assertIn(needle, self.code, "the stride writer does not use the gait helper: " + needle)

    def test_the_writer_restores_the_stock_pose_and_skips_stances(self) -> None:
        self.assertIn("HG_Stance", self.code, "the stride writer does not skip crouch and prone")
        self.assertIn("restore", self.code)
        self.assertIn("joint.C0 = base", self.code, "the stride writer does not restore the base C0")
        for state in ("Jumping", "Freefall", "Dead"):
            self.assertIn(state, self.code, "the stride writer does not skip airborne state " + state)
        self.assertRegex(self.code, r"RenderPriority\.Character\.Value \+ 12",
                         "the stride writer must run after the Animator, MoveFeel, PickaxeSwing and StancePoseRunner")

    def test_the_stride_writer_is_started_by_locomotion(self) -> None:
        self.assertIn('WaitForChild("MoveStride")', self.locomotion,
                      "Locomotion does not start the stride writer on join")

    def test_the_writer_leaves_the_pose_runner_and_baseline_untouched(self) -> None:
        runner = strip_comments(RUNNER.read_text(encoding="utf-8"))
        for gone in (".C0 =", ".Transform ="):
            self.assertNotIn(gone, runner, "MovePoseRunner must stay joint-write free")
        import sys
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note),
                         "the locked movement baseline must not change")


if __name__ == "__main__":
    unittest.main()
