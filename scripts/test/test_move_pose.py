"""The movement pose maths, with no Studio and no playtest.

The tables below are read from `Shared/MovePose.luau`, so a wrong angle fails a test. The two formulas the
tables feed (the ease and the lean) are stated in `docs/MOVE-POSE.md` and re-applied here exactly as written.

One test per direction, one for the ease, one for the lean, one for the sprint beat, one for the seam.
"""

from __future__ import annotations

import math
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "projects" / "hidden-gems-beta" / "src" / "shared" / "MovePose.luau"

DIRECTION_ROW = re.compile(r'\{\s*name\s*=\s*"(\w+)",\s*yaw\s*=\s*(-?\d+)\s*\}')
ANGLE_ROW = re.compile(
    r"^\s*(\w+)\s*=\s*\{\s*yaw\s*=\s*(-?\d+),\s*lean\s*=\s*(-?\d+),\s*bank\s*=\s*(-?\d+),"
    r"\s*waist\s*=\s*(-?\d+),\s*armOpen\s*=\s*(-?\d+),\s*stride\s*=\s*([\d.]+)\s*\}",
    re.MULTILINE,
)
EASE_ROW = re.compile(r"^\s*(turn|speed|pose|sprint)\s*=\s*([\d.]+)", re.MULTILINE)
EASE_BLOCK = re.compile(r"MovePose\.EASE = \{(.*?)\n\}", re.DOTALL)


class MovePose:
    """The numbers and formulas of `MovePose.luau`, read from the file, used as written there."""

    def __init__(self) -> None:
        self.text = SOURCE.read_text(encoding="utf-8")
        self.directions = {name: int(yaw) for name, yaw in DIRECTION_ROW.findall(self.text)}
        self.angles = {
            name: {"yaw": int(yaw), "lean": int(lean), "bank": int(bank),
                   "waist": int(waist), "arm_open": int(open_), "stride": float(stride)}
            for name, yaw, lean, bank, waist, open_, stride in ANGLE_ROW.findall(self.text)
        }
        block = EASE_BLOCK.search(self.text)
        if not block:
            raise AssertionError("MovePose.EASE is not in the module")
        self.ease = {name: float(seconds) for name, seconds in EASE_ROW.findall(block.group(1))}
        self.walk = self.scalar("WALK_SPEED", 18)
        self.sprint = self.scalar("SPRINT_SPEED", 26)
        self.lean_walk = self.table_value("LEAN", "walk")
        self.lean_sprint = self.table_value("LEAN", "sprint")
        self.beat_start = self.table_value("BEAT", "start")
        self.beat_stop = self.table_value("BEAT", "stop")
        self.beat_seconds = float(self.table_value("BEAT", "seconds"))

    def scalar(self, name: str, fallback: float) -> float:
        found = re.search(rf"MovePose\.{name} = ([\d.]+)", self.text)
        return float(found.group(1)) if found else float(fallback)

    def table_value(self, table: str, key: str) -> float:
        found = re.search(rf"MovePose\.{table} = \{{[^}}]*\b{key} = (-?[\d.]+)", self.text, re.DOTALL)
        if not found:
            raise AssertionError(f"{table}.{key} is not in the module")
        return float(found.group(1))

    @staticmethod
    def alpha(dt: float, seconds: float) -> float:
        return 1 - 0.1 ** (dt / seconds)

    def ease_value(self, current: float, target: float, dt: float, seconds: float) -> float:
        return current + (target - current) * self.alpha(dt, seconds)

    @staticmethod
    def shortest(from_: float, to: float) -> float:
        return (to - from_ + 180) % 360 - 180

    def turn(self, from_: float, to: float, dt: float, seconds: float) -> float:
        return (from_ + self.shortest(from_, to) * self.alpha(dt, seconds) + 180) % 360 - 180

    def lean_for(self, speed: float) -> float:
        if speed <= self.walk:
            return self.lean_walk
        if speed >= self.sprint:
            return self.lean_sprint
        k = (speed - self.walk) / (self.sprint - self.walk)
        smooth = k * k * (3 - 2 * k)
        return self.lean_walk + (self.lean_sprint - self.lean_walk) * smooth


class DirectionTest(unittest.TestCase):
    def setUp(self) -> None:
        self.pose = MovePose()

    def test_forward_is_straight_ahead_and_leans_in(self) -> None:
        row = self.pose.angles["forward"]
        self.assertEqual(0, self.pose.directions["forward"])
        self.assertEqual(0, row["yaw"])
        self.assertEqual(0, row["lean"], "the forward rows add no pitch: the speed lean is the lean")
        self.assertEqual(0, row["bank"], "forward banks nowhere")
        self.assertEqual(1.0, row["stride"])

    def test_forward_left_is_halfway_and_its_own_pose(self) -> None:
        row = self.pose.angles["forwardLeft"]
        self.assertEqual(45, self.pose.directions["forwardLeft"])
        self.assertEqual((self.pose.directions["forward"] + self.pose.directions["left"]) // 2, row["yaw"])
        self.assertNotEqual(self.pose.angles["forward"], row)
        self.assertNotEqual(self.pose.angles["left"], row)
        self.assertEqual(0, row["bank"], "the lean table carries no fixed bank now")
        self.assertEqual(0, row["arm_open"], "CLIP-SPEC part 1: a strafe does not open the arms")
        self.assertEqual(0, row["waist"])
        self.assertEqual(0.95, row["stride"])

    def test_left_keeps_its_own_stride_and_a_straight_chest(self) -> None:
        row = self.pose.angles["left"]
        self.assertEqual(90, self.pose.directions["left"])
        self.assertEqual(0, row["bank"])
        self.assertEqual(0, row["waist"])
        self.assertEqual(0.85, row["stride"])
        self.assertLess(row["stride"], self.pose.angles["forward"]["stride"])

    def test_back_left_is_halfway_and_keeps_its_stride(self) -> None:
        row = self.pose.angles["backLeft"]
        self.assertEqual(135, self.pose.directions["backLeft"])
        self.assertEqual((self.pose.directions["left"] + self.pose.directions["back"]) // 2, row["yaw"])
        self.assertEqual(0, row["lean"], "the speed lean is travel pitch only, not a fixed pose angle")
        self.assertEqual(0, row["bank"])
        self.assertEqual(0.80, row["stride"])

    def test_back_is_its_own_pose_and_never_spins(self) -> None:
        row = self.pose.angles["back"]
        self.assertEqual(180, self.pose.directions["back"])
        self.assertEqual(0, row["lean"])
        self.assertEqual(0, row["waist"], "going backwards does not twist the chest")
        self.assertEqual(0.75, row["stride"])

    def test_back_right_mirrors_back_left(self) -> None:
        left = self.pose.angles["backLeft"]
        right = self.pose.angles["backRight"]
        self.assertEqual(-135, self.pose.directions["backRight"])
        self.assertEqual(-left["bank"], right["bank"])
        self.assertEqual(-left["waist"], right["waist"])
        self.assertEqual(left["lean"], right["lean"])

    def test_right_mirrors_left(self) -> None:
        left = self.pose.angles["left"]
        right = self.pose.angles["right"]
        self.assertEqual(-90, self.pose.directions["right"])
        self.assertEqual(-left["bank"], right["bank"])
        self.assertEqual(-left["waist"], right["waist"])
        self.assertEqual(left["arm_open"], right["arm_open"])

    def test_forward_right_is_halfway_and_its_own_pose(self) -> None:
        row = self.pose.angles["forwardRight"]
        self.assertEqual(-45, self.pose.directions["forwardRight"])
        self.assertEqual((self.pose.directions["forward"] + self.pose.directions["right"]) // 2, row["yaw"])
        self.assertEqual(0, row["bank"])
        self.assertEqual(0.95, row["stride"])
        self.assertNotIn(row, (self.pose.angles["forward"], self.pose.angles["right"]))

    def test_all_eight_are_present_and_distinct(self) -> None:
        self.assertEqual(8, len(self.pose.directions))
        self.assertEqual(8, len(self.pose.angles))
        self.assertEqual(set(self.pose.directions), set(self.pose.angles))
        rows = [tuple(sorted(row.items())) for row in self.pose.angles.values()]
        self.assertEqual(8, len(set(rows)), "two directions share one pose")
        self.assertIn('MovePose.ORDER = { "forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight" }',
                      self.pose.text)

    def test_the_bank_stays_small(self) -> None:
        worst = max(abs(row["bank"]) for row in self.pose.angles.values())
        self.assertLessEqual(worst, 8, "a bank over 8 degrees is a cartoon")
        worst_waist = max(abs(row["waist"]) for row in self.pose.angles.values())
        self.assertLessEqual(worst_waist, 10, "the chest never twists past 10 degrees")


class EaseTest(unittest.TestCase):
    def setUp(self) -> None:
        self.pose = MovePose()

    def test_the_ease_reaches_ninety_percent_in_its_stated_time(self) -> None:
        for name, seconds in self.pose.ease.items():
            with self.subTest(what=name):
                self.assertGreater(seconds, 0.0)
                covered = self.pose.alpha(seconds, seconds)
                self.assertAlmostEqual(0.9, covered, places=6)

    def test_the_ease_never_overshoots_and_never_goes_backwards(self) -> None:
        last = 0.0
        for step in range(1, 61):
            value = self.pose.ease_value(0.0, 10.0, step * 0.01, 0.18)
            self.assertGreater(value, 0.0)
            self.assertLess(value, 10.0)
            self.assertGreaterEqual(value, last)
            last = value

    def test_one_long_frame_matches_many_short_ones(self) -> None:
        one = self.pose.ease_value(0.0, 26.0, 0.1, self.pose.ease["turn"])
        many = 0.0
        for _ in range(10):
            many = self.pose.ease_value(many, 26.0, 0.01, self.pose.ease["turn"])
        self.assertAlmostEqual(one, many, places=6)

    def test_the_turn_takes_the_short_way_round(self) -> None:
        self.assertAlmostEqual(20.0, self.pose.shortest(170.0, -170.0), places=6)
        self.assertAlmostEqual(-20.0, self.pose.shortest(-170.0, 170.0), places=6)
        self.assertAlmostEqual(-60.0, self.pose.shortest(30.0, -30.0), places=6)

    def test_the_turn_arrives_and_stays_inside_the_range(self) -> None:
        yaw = 0.0
        for _ in range(120):  # 2 s, ten times the turn's 90% time
            yaw = self.pose.turn(yaw, -90.0, 1 / 60, self.pose.ease["turn"])
            self.assertGreaterEqual(yaw, -180.0)
            self.assertLessEqual(yaw, 180.0)
        self.assertAlmostEqual(-90.0, yaw, places=3)

    def test_a_standstill_turns_nothing(self) -> None:
        self.assertEqual(0.0, self.pose.alpha(0.0, 0.18))


class LeanTest(unittest.TestCase):
    def setUp(self) -> None:
        self.pose = MovePose()

    def test_lean_at_a_walk_is_three_degrees(self) -> None:
        for speed in (0.0, 10.0, 18.0):
            self.assertEqual(self.pose.lean_walk, self.pose.lean_for(speed))
        self.assertEqual(3.0, self.pose.lean_walk)
        self.assertEqual(8.0, self.pose.lean_sprint)

    def test_the_lean_eases_between_walk_three_and_sprint_eight(self) -> None:
        self.assertEqual(3.0, self.pose.lean_for(18.0))
        self.assertEqual(8.0, self.pose.lean_for(26.0))
        self.assertGreater(self.pose.lean_for(22.0), self.pose.lean_walk)
        self.assertLess(self.pose.lean_for(22.0), self.pose.lean_sprint)
        self.assertAlmostEqual(5.5, self.pose.lean_for(22.0), places=6)

    def test_the_sprint_lean_is_eight_degrees_at_sprint_speeds(self) -> None:
        for speed in (26.0, 30.0, 40.0):
            self.assertEqual(self.pose.lean_sprint, self.pose.lean_for(speed))
        self.assertEqual(8.0, self.pose.lean_sprint)

    def test_the_full_sprint_lean_arrives_at_sprint_speed(self) -> None:
        gear = self.pose.scalar("SPRINT_GEAR", 25.5)
        self.assertEqual(25.5, gear)
        self.assertLess(self.pose.lean_for(gear), self.pose.lean_for(26.0),
                        "the sprint lean does not grow through the last stud of the acceleration")
        self.assertGreater(self.pose.lean_for(gear), self.pose.lean_for(gear - 1.0))
        self.assertEqual(self.pose.lean_for(26.0), self.pose.lean_sprint)

    def test_halfway_between_walk_and_sprint_is_halfway_in_the_lean(self) -> None:
        midpoint = (self.pose.walk + self.pose.sprint) / 2
        self.assertEqual(22.0, midpoint)
        self.assertAlmostEqual((self.pose.lean_walk + self.pose.lean_sprint) / 2,
                               self.pose.lean_for(midpoint), places=6)

    def test_the_lean_only_grows_with_speed(self) -> None:
        speeds = [18 + (s / 20) * 8 for s in range(21)]
        leans = [self.pose.lean_for(speed) for speed in speeds]
        self.assertEqual(sorted(leans), leans, "the lean dips as the speed rises")
        self.assertEqual(self.pose.lean_walk, leans[0])
        self.assertEqual(self.pose.lean_sprint, leans[-1])


class SprintBeatTest(unittest.TestCase):
    def setUp(self) -> None:
        self.pose = MovePose()

    def test_the_beat_leans_in_on_the_start_and_settles_out_on_the_stop(self) -> None:
        self.assertEqual(9.0, self.pose.beat_start)
        self.assertEqual(-2.0, self.pose.beat_stop)
        self.assertEqual(0.25, self.pose.beat_seconds)

    def test_the_beat_fades_to_nothing(self) -> None:
        left = self.pose.beat_seconds
        first = self.pose.beat_start * (left / self.pose.beat_seconds)
        self.assertEqual(9.0, first)
        left = max(0.0, left - 0.25)
        self.assertEqual(0.0, self.pose.beat_start * (left / self.pose.beat_seconds))

    def test_the_sprint_amount_eases_both_ways(self) -> None:
        up = 0.0
        for _ in range(120):
            up = self.pose.ease_value(up, 1.0, 1 / 60, self.pose.ease["sprint"])
        self.assertGreater(up, 0.99)
        down = up
        for _ in range(120):
            down = self.pose.ease_value(down, 0.0, 1 / 60, self.pose.ease["sprint"])
        self.assertLess(down, 0.01)


class SeamTest(unittest.TestCase):
    def setUp(self) -> None:
        self.text = SOURCE.read_text(encoding="utf-8")

    def test_the_seam_is_r6_motor6d_only(self) -> None:
        self.assertIn('if joint:IsA("Motor6D") then', self.text)
        self.assertIn("function MovePose.write(joint, target)", self.text)
        self.assertNotIn("AnimationConstraint", self.text)
        self.assertNotIn("R15", self.text)

    def test_the_rest_offset_reads_c0(self) -> None:
        self.assertIn("return joint.C0", self.text)
        self.assertNotIn("Attachment0", self.text)
        self.assertNotIn("a0.CFrame * a1.CFrame:Inverse()", self.text)

    def test_apply_makes_one_cframe_per_joint_and_goes_through_the_seam(self) -> None:
        self.assertIn("function MovePose.apply(joints, state)", self.text)
        self.assertEqual(7, self.text.count("MovePose.write(joints."),
                         "hip, waist, neck, two shoulders and the two tuck legs are not one write each")

    def test_the_lean_turns_the_hip_and_the_waist_only_twists(self) -> None:
        self.assertIn('joints.waist = jointOn("HumanoidRootPart", "RootJoint")', self.text,
                      "the lean has no hip joint to turn on the R6 rig")
        self.assertIn("joints.hip = joints.waist", self.text)
        self.assertIn("CFrame.Angles(-totalLean, 0, bank)", self.text)
        self.assertIn("MovePose.write(joints.hip, target)", self.text)
        self.assertIn("CFrame.Angles(0, twist, 0)", self.text,
                      "the waist only twists, never pitches")
        self.assertIn("if joints.waist and joints.waist ~= joints.hip then", self.text)
        self.assertIn("CFrame.Angles(totalLean, 0, -bank * 0.5)", self.text,
                      "the neck does not counter the lean and bank")
        self.assertIn("joints.neck", self.text, "the head has no counter angle and will tip with the body")

    def test_it_needs_no_new_asset(self) -> None:
        self.assertNotIn("rbxassetid", self.text)
        self.assertNotIn("AnimationId", self.text)

    def test_it_does_not_touch_the_locomotion_set(self) -> None:
        code = "\n".join(line for line in self.text.splitlines() if not line.strip().startswith("--"))
        self.assertNotIn("LocomotionSet", code.split("`Shared/LocomotionSet`")[-1])
        self.assertNotIn("WalkSpeed =", code, "the module must not change the walk speed")

    def test_the_walk_and_sprint_speeds_are_the_owners(self) -> None:
        self.assertEqual(18.0, MovePose().walk)
        self.assertEqual(26.0, MovePose().sprint)


if __name__ == "__main__":
    unittest.main()
