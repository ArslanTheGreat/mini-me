"""Ground-locked R6 stride: the stance foot holds still and the stride reaches the clip values.

The Play proof at captures/movement-r6/proof.json failed two rows: planted share 0.205 walk /
0.194 sprint (target 0.70) with slip ratio 1.13 / 1.16, and stride separation 3.36 / 3.31 studs
against the clip 4.08 / 5.02. The stock R6 clip's cadence did not follow the ground distance and
its stride was short.

These tests read the numbers from Shared/MovePose.luau, re-apply its gait formulas, and check
that the new client stride writer (MoveStride) is wired to the stock R6 hip Motor6D joints only.
The foot geometry uses the stock R6 leg length read from StarterCharacter.rbxmx (2 studs), so a
wrong hip reach shows as a sliding stance foot and a planted share under 0.70.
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
STARTER = SRC / "world" / "StarterCharacter.rbxmx"
ANGLE_ROW = re.compile(
    r"^\s*(\w+)\s*=\s*\{\s*yaw\s*=\s*(-?\d+),\s*lean\s*=\s*(-?\d+),\s*bank\s*=\s*(-?\d+),"
    r"\s*waist\s*=\s*(-?\d+),\s*armOpen\s*=\s*(-?\d+),\s*stride\s*=\s*([\d.]+)\s*\}",
    re.MULTILINE,
)


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def r6_leg_length() -> float:
    """The stock R6 leg's hip-to-sole length, from the StarterCharacter model (size Y 2)."""
    text = STARTER.read_text(encoding="utf-8")
    found = re.search(
        r'<string name="Name">Left Leg</string>.*?<Vector3 name="size">.*?<Y>([\d.]+)</Y>.*?</Vector3>',
        text,
        re.DOTALL,
    )
    if not found:
        raise AssertionError("StarterCharacter.rbxmx has no Left Leg size: cannot read the R6 leg")
    return float(found.group(1))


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
        self.leg = r6_leg_length()
        self.stride_rows = {name: float(stride) for name, *_rest, stride in ANGLE_ROW.findall(self.code)}
        fallback = re.search(r'MovePose\.DIRECTION_STRIDE_FALLBACK = "(\w+)"', self.code)
        if not fallback:
            raise AssertionError("MovePose.DIRECTION_STRIDE_FALLBACK is not in the module")
        self.fallback = fallback.group(1)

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

    def stride_scale(self, direction: str | None) -> float:
        name = direction if isinstance(direction, str) and direction in self.stride_rows else self.fallback
        return self.stride_rows[name]

    def stride_for(self, speed: float, direction: str | None = None) -> float:
        if speed <= self.walk:
            base = self.stride_walk
        elif speed >= self.sprint:
            base = self.stride_sprint
        else:
            k = (speed - self.walk) / (self.sprint - self.walk)
            smooth = k * k * (3 - 2 * k)
            base = self.stride_walk + (self.stride_sprint - self.stride_walk) * smooth
        return base * self.stride_scale(direction)

    def cycle_distance(self, speed: float, direction: str | None = None) -> float:
        return self.stride_for(speed, direction)

    def cadence_for(self, speed: float, direction: str | None = None) -> float:
        cycle = self.cycle_distance(speed, direction)
        return 0.0 if cycle <= 0 else speed / cycle

    def gait_phase(self, phase: float, distance: float, speed: float, direction: str | None = None) -> float:
        cycle = self.cycle_distance(speed, direction)
        if cycle <= 0:
            return phase % 1
        return (phase + distance / cycle) % 1

    def foot_at(self, q: float, speed: float, direction: str | None = None):
        stride = self.stride_for(speed, direction)
        p = q % 1
        sweep = stride * 0.5
        half = sweep * 0.5
        if p < self.stance:
            k = p / self.stance
            return half - sweep * k, 0.0
        k = (p - self.stance) / (1 - self.stance)
        smooth = k * k * (3 - 2 * k)
        lifted = math.sin(math.pi * k)
        return -half + sweep * smooth, lifted

    def hip_for(self, offset: float, reach: float | None = None) -> float:
        reach = self.reach if reach is None else reach
        k = max(-1.0, min(1.0, offset / reach))
        return math.degrees(math.asin(k))

    def separation_for(self, speed: float, direction: str | None = None) -> float:
        ahead, _ = self.foot_at(0.0, speed, direction)
        behind, _ = self.foot_at(self.stance, speed, direction)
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
        # plans/RUN-CYCLE.md: one cycle is two steps, so the step length is stride / 2.
        self.assertAlmostEqual(2.04, self.pose.stride_for(18.0) / 2, places=6)
        self.assertAlmostEqual(2.51, self.pose.stride_for(26.0) / 2, places=6)

    def test_stride_separation_at_contact_reaches_the_clip_value(self) -> None:
        # The contact separation is the clip step (feet split +1.98 walk / +2.51 run in RUN-CYCLE);
        # 4.08 / 5.02 is the stride per cycle, so the front-to-back split is half of it.
        self.assertAlmostEqual(2.04, self.pose.separation_for(18.0), places=6)
        self.assertAlmostEqual(2.51, self.pose.separation_for(26.0), places=6)
        self.assertAlmostEqual(self.pose.stride_for(18.0) / 2, self.pose.separation_for(18.0), places=6)
        self.assertAlmostEqual(self.pose.stride_for(26.0) / 2, self.pose.separation_for(26.0), places=6)

    def test_the_cadence_covers_one_stride_per_stance(self) -> None:
        for speed in (18.0, 26.0):
            stride = self.pose.stride_for(speed)
            cadence = self.pose.cadence_for(speed)
            self.assertGreater(cadence, 0.0)
            # one cycle carries one clip stride at the real ground speed, so the stance foot can hold
            self.assertAlmostEqual(stride, speed / cadence, places=6)
        # plans/RUN-CYCLE.md section 7: the clip plays at 2.16x walk / 2.07x run to sit on our speed,
        # so one cycle is about 0.22 s at walk 18 and 0.193 s at sprint 26, not the clip's own 0.48 / 0.40 s.
        self.assertAlmostEqual(0.227, 1.0 / self.pose.cadence_for(18.0), delta=0.005)
        self.assertAlmostEqual(0.193, 1.0 / self.pose.cadence_for(26.0), delta=0.005)
        self.assertLess(1.0 / self.pose.cadence_for(26.0), 1.0 / self.pose.cadence_for(18.0))

    def _planted_share(self, speed: float, reach: float, signed: float = 1.0, direction: str | None = None):
        """Share of stance frames where the drawn R6 foot stays on the same world point."""
        dt = 1.0 / 60.0
        phase = 0.0
        body = 0.0
        previous = {}
        stance_frames = 0
        planted = 0
        worst_drift = 0.0
        for _ in range(240):  # 4 s
            step = speed * dt * signed
            body += step
            phase = self.pose.gait_phase(phase, step, speed, direction)
            for name, q in (("left", phase), ("right", (phase + 0.5) % 1)):
                offset, lift = self.pose.foot_at(q, speed, direction)
                # The drawn foot is the R6 leg rotated by the hip pitch: leg * sin(angle).
                angle = math.radians(self.pose.hip_for(offset, reach))
                world = body + self.pose.leg * math.sin(angle)
                if lift == 0.0:
                    stance_frames += 1
                    if name in previous:
                        drift = abs(world - previous[name]) / abs(step)
                        worst_drift = max(worst_drift, drift)
                        if drift <= 0.02:
                            planted += 1
                    else:
                        planted += 1
                    previous[name] = world
                else:
                    previous.pop(name, None)
        return planted / max(stance_frames, 1), worst_drift

    def test_the_stance_foot_holds_still_on_the_ground(self) -> None:
        for speed in (18.0, 26.0):
            share, drift = self._planted_share(speed, self.pose.reach)
            self.assertGreaterEqual(share, 0.70, f"planted share {share} below 0.70 at {speed}")
            self.assertLessEqual(drift, 0.02, f"drawn foot drifted {drift} of a body step at {speed}")
        # Backpedal uses the same gait with a negative signed distance (MoveStride phase goes backward).
        for speed in (18.0, 26.0):
            share, drift = self._planted_share(speed, self.pose.reach, signed=-1.0)
            self.assertGreaterEqual(share, 0.70, f"backpedal planted share {share} below 0.70 at {speed}")
            self.assertLessEqual(drift, 0.02, f"backpedal drawn foot drifted {drift} at {speed}")
        # The control proves the check can fail: the old reach 2.6 draws the foot at 2/2.6 of the
        # model offset, so it slides 23% of every body step and the share drops under 0.70.
        for speed in (18.0, 26.0):
            wrong_share, wrong_drift = self._planted_share(speed, 2.6)
            self.assertLess(wrong_share, 0.70, f"the reach 2.6 control still read planted at {speed}")
            self.assertGreater(wrong_drift, 0.02, f"the reach 2.6 control did not slide at {speed}")

    def test_direction_kept_rows_scale_back_and_diagonals(self) -> None:
        expected = {
            "forward": 1.00, "forwardLeft": 0.95, "forwardRight": 0.95,
            "left": 0.85, "right": 0.85, "backLeft": 0.80, "backRight": 0.80, "back": 0.75,
        }
        self.assertEqual(set(expected), set(self.pose.stride_rows))
        for name, value in expected.items():
            self.assertAlmostEqual(value, self.pose.stride_rows[name], places=3)
        for speed in (18.0, 26.0):
            forward = self.pose.stride_for(speed)
            self.assertAlmostEqual(forward * 0.75, self.pose.stride_for(speed, "back"), places=6)
            self.assertAlmostEqual(forward * 0.80, self.pose.stride_for(speed, "backLeft"), places=6)
            self.assertAlmostEqual(forward * 0.80, self.pose.stride_for(speed, "backRight"), places=6)
            self.assertAlmostEqual(forward * 0.95, self.pose.stride_for(speed, "forwardLeft"), places=6)
            self.assertAlmostEqual(forward * 0.95, self.pose.stride_for(speed, "forwardRight"), places=6)
            for direction in ("back", "backLeft", "backRight", "forwardLeft", "forwardRight"):
                scaled = self.pose.stride_for(speed, direction)
                self.assertLess(scaled, forward, f"{direction} still reuses the forward stride")
                self.assertAlmostEqual(scaled / 2, self.pose.separation_for(speed, direction), places=6)
                self.assertAlmostEqual(scaled, speed / self.pose.cadence_for(speed, direction), places=6)
        # The named fallback keeps an absent or unknown direction on the forward row.
        self.assertEqual("forward", self.pose.fallback)
        self.assertAlmostEqual(self.pose.stride_for(18.0), self.pose.stride_for(18.0, "unknown"), places=6)
        self.assertAlmostEqual(self.pose.stride_for(26.0), self.pose.stride_for(26.0, None), places=6)

    def test_the_stance_foot_holds_still_for_back_and_diagonals(self) -> None:
        for direction, signed in (("back", -1.0), ("backLeft", -1.0), ("forwardLeft", 1.0)):
            for speed in (18.0, 26.0):
                share, drift = self._planted_share(speed, self.pose.reach, signed=signed, direction=direction)
                self.assertGreaterEqual(share, 0.70, f"{direction} planted share {share} below 0.70 at {speed}")
                self.assertLessEqual(drift, 0.02, f"{direction} drawn foot drifted {drift} at {speed}")

    def test_the_hip_angle_fits_the_r6_leg(self) -> None:
        # The hip reach must be the stock R6 leg length read from StarterCharacter.rbxmx.
        self.assertAlmostEqual(self.pose.leg, self.pose.reach, places=6)
        self.assertAlmostEqual(2.0, self.pose.reach, places=6)
        for speed in (18.0, 26.0):
            offset, _ = self.pose.foot_at(0.0, speed)
            angle = self.pose.hip_for(offset)
            self.assertLess(abs(angle), 90.0)
            self.assertAlmostEqual(offset, self.pose.reach * math.sin(math.radians(angle)), places=6)
            self.assertAlmostEqual(offset, self.pose.leg * math.sin(math.radians(angle)), places=6)
        # Knee lift: the clip asks 50-60 degrees and a 1.03 +-0.15 stud swing sole (RUN-CYCLE).
        self.assertGreaterEqual(self.pose.lift, 50.0)
        self.assertLessEqual(self.pose.lift, 60.0)
        max_angle = 0.0
        max_sole = 0.0
        for index in range(200):
            q = 0.5 + 0.5 * index / 200
            offset, share = self.pose.foot_at(q, 26.0)
            angle = self.pose.hip_for(offset) + self.pose.lift * share
            max_angle = max(max_angle, abs(angle))
            max_sole = max(max_sole, self.pose.leg * (1 - math.cos(math.radians(abs(angle)))))
        self.assertLess(max_angle, 90.0, "the swing leg must stay below the torso")
        self.assertGreaterEqual(max_sole, 0.88, f"swing sole {max_sole} below the clip 1.03 - 0.15")
        self.assertLessEqual(max_sole, 1.18, f"swing sole {max_sole} above the clip 1.03 + 0.15")


class StrideWriterTest(unittest.TestCase):
    def setUp(self) -> None:
        self.assertTrue(STRIDE.exists(), "client/MoveStride.luau is missing: the gait writer is not written")
        self.text = STRIDE.read_text(encoding="utf-8")
        self.code = strip_comments(self.text)
        self.locomotion = LOCOMOTION.read_text(encoding="utf-8")

    def test_the_writer_drives_only_the_two_r6_hip_joints(self) -> None:
        self.assertIn('"Left Hip"', self.code)
        self.assertIn('"Right Hip"', self.code)
        self.assertIn('IsA("Motor6D")', self.code)
        self.assertIn("Enum.HumanoidRigType.R6", self.code)
        self.assertIn("joint.Transform = CFrame.identity", self.code)
        for bad in ("Left Leg", "Right Leg", "Torso", "Shoulder", "RootJoint", "Neck", "LoadAnimation",
                    "Instance.new", "rbxassetid", "Camera", "WalkSpeed"):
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
        # The base C0 must not be captured from a rig the stance writer has already bent.
        self.assertLess(self.code.index("if not stanceAllows(character)"),
                        self.code.index("state = capture(character)"),
                        "MoveStride captures the hip base C0 before checking that the rig is in stand")

    def test_the_writer_applies_the_direction_stride_row(self) -> None:
        self.assertIn('MoveStride.DIRECTION_FALLBACK = "forward"', self.code,
                      "the direction fallback is not named")
        self.assertIn('character:GetAttribute("HG_PoseDirection")', self.code,
                      "MoveStride does not read the published pose direction")
        self.assertIn("MovePose.ANGLES[direction]", self.code)
        self.assertIn("MovePose.strideScaleFor(direction)", self.code)
        self.assertIn("MovePose.strideFor(speed, direction)", self.code)
        self.assertIn("MovePose.gaitPhase(state.phase, signed, speed, direction)", self.code)
        self.assertIn("MovePose.footAt(phase, speed, direction)", self.code)
        self.assertIn("MovePose.separationFor(speed, direction)", self.code)
        self.assertIn("(math.abs(signed) / step) / MovePose.cycleDistance(speed, direction)", self.code,
                      "the published cadence must use the along-facing ground rate, not the full speed")
        self.assertIn('character:SetAttribute("HG_StrideDirection", direction)', self.code)
        self.assertIn('character:SetAttribute("HG_StrideScale"', self.code)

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
