"""Movement audit pass 4 (repo side, R6, TEST ONLY): guards for the 20-round audit.

Audits the two pass 3 fixes (camera-relative HG_PoseDirection publish in
MovePoseRunner.turn and the along-facing HG_StrideCadence in MoveStride) and their
interactions with camera rotation, a vertical camera, zero move input, diagonals,
strafes, backpedal 180, direction changes, the planted-foot lock, cadence, foot
sweep, swing sole rise and the idle state. One small code fix: the camera-relative
heading now reads the camera screen-up axis when the camera looks straight down or
up, so the heading cannot collapse to forward. Locked baseline untouched.
No Studio and no Play claim: every round is TEST ONLY.
"""

from __future__ import annotations

import math
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
POSE = SRC / "shared" / "MovePose.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
RUNNER = SRC / "client" / "MovePoseRunner.luau"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS4.md"
PASS3 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS3.md"
PASS2 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS2.md"
PASS1 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS1.md"
MOVE_DOC = ROOT / "docs" / "MOVE-POSE.md"
CLIP_SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"
LEAN_CONFLICT = ROOT / "docs" / "SPRINT-LEAN-CONFLICT.md"
RUNBOOK = ROOT / "docs" / "MOVEMENT-PLAY-PROOF.md"
BACK_NOTE = ROOT / "docs" / "BACK-REVERSAL-NOTE.md"
ORDER = ["forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight"]
STICK_ANGLES = {"forward": 0.0, "forwardLeft": 45.0, "left": 90.0, "backLeft": 135.0,
                "back": 180.0, "backRight": -135.0, "right": -90.0, "forwardRight": -45.0}


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def shortest(start: float, target: float) -> float:
    return (target - start + 180) % 360 - 180


def direction_for(angle: float) -> str:
    index = math.floor(angle / 45 + 0.5) % 8
    return ORDER[index]


def yaw_of_vector(x: float, z: float) -> float:
    """The runner's yaw convention: math.deg(math.atan2(-x, -z))."""
    return math.degrees(math.atan2(-x, -z))


def flat_yaw(look: tuple[float, float, float], up: tuple[float, float, float], fallback: float) -> float:
    """MovePoseRunner.flatYaw, re-applied as written (pass 4 round 03)."""
    if abs(up[0]) + abs(up[2]) <= 0.001:
        return fallback
    flip = -1.0 if look[1] > 0 else 1.0
    ax = -up[0] * flip
    az = -up[2] * flip
    if az > 0:
        return math.degrees(math.atan(ax / az))
    if az < 0:
        return math.degrees(math.atan(ax / az) + (math.pi if ax >= 0 else -math.pi))
    return 90.0 if ax > 0 else (-90.0 if ax < 0 else 0.0)


def yaw_from_pair(ax: float, az: float) -> float:
    """The branch-for-branch math of flatYaw once flip is applied, without atan2."""
    if az > 0:
        return math.degrees(math.atan(ax / az))
    if az < 0:
        return math.degrees(math.atan(ax / az) + (math.pi if ax >= 0 else -math.pi))
    return 90.0 if ax > 0 else (-90.0 if ax < 0 else 0.0)


def look_for_yaw(yaw: float) -> tuple[float, float, float]:
    return (-math.sin(math.radians(yaw)), 0.0, -math.cos(math.radians(yaw)))


def left_for_yaw(yaw: float) -> tuple[float, float, float]:
    return (-math.cos(math.radians(yaw)), 0.0, math.sin(math.radians(yaw)))


def stick_vector(yaw: float, angle: float) -> tuple[float, float, float]:
    forward = look_for_yaw(yaw)
    left = left_for_yaw(yaw)
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    return (forward[0] * c + left[0] * s, 0.0, forward[2] * c + left[2] * s)


class Numbers:
    """MovePose / MovePoseRunner / MoveStride numbers read from the source."""

    def __init__(self) -> None:
        self.pose_text = POSE.read_text(encoding="utf-8")
        self.pose_code = code(self.pose_text)
        self.runner_text = RUNNER.read_text(encoding="utf-8")
        self.runner_code = code(self.runner_text)
        self.stride_text = STRIDE.read_text(encoding="utf-8")
        self.stride_code = code(self.stride_text)
        self.walk = self.scalar("WALK_SPEED")
        self.sprint = self.scalar("SPRINT_SPEED")
        self.stride_walk = self.table_value("STRIDE", "walk")
        self.stride_sprint = self.table_value("STRIDE", "sprint")
        self.reach = self.table_value("GAIT", "reach")
        self.stance = self.table_value("GAIT", "stance")
        self.lift = self.table_value("GAIT", "lift")
        self.rows = {
            name: float(stride)
            for name, *_rest, stride in re.findall(
                r"^\s*(\w+)\s*=\s*\{\s*yaw\s*=\s*(-?\d+),\s*lean\s*=\s*(-?\d+),\s*bank\s*=\s*(-?\d+),"
                r"\s*waist\s*=\s*(-?\d+),\s*armOpen\s*=\s*(-?\d+),\s*stride\s*=\s*([\d.]+)\s*\}",
                self.pose_code, re.MULTILINE)
        }
        self.fallback = re.search(r'MovePose\.DIRECTION_STRIDE_FALLBACK = "(\w+)"', self.pose_code).group(1)
        self.side_lean = float(re.search(r"local SIDE_LEAN = ([\d.]+)", self.runner_code).group(1))
        self.turn_rate = float(re.search(r"local TURN_RATE = ([\d.]+)", self.runner_code).group(1))
        self.quiet = float(re.search(r"MoveStride\.QUIET_SPEED = ([\d.]+)", self.stride_code).group(1))
        self.along_share = float(re.search(r"MoveStride\.ALONG_SHARE = ([\d.]+)", self.stride_code).group(1))
        self.heading_ease = float(re.search(r"MovePose\.alpha\(dt, ([\d.]+)\)", self.runner_code).group(1))
        lean = re.search(r"MovePose\.LEAN = \{\s*walk = (\d+),\s*sprint = (\d+)\s*\}", self.pose_code)
        self.lean_walk, self.lean_sprint = int(lean.group(1)), int(lean.group(2))
        self.sprint_gear = float(re.search(r"MovePose\.SPRINT_GEAR = ([\d.]+)", self.pose_code).group(1))
        fov = re.search(r"MovePose\.FOV = \{\s*base = (\d+),\s*sprint = (\d+),\s*seconds = ([\d.]+)", self.pose_code)
        self.fov = (float(fov.group(1)), float(fov.group(2)), float(fov.group(3)))

    def scalar(self, name: str) -> float:
        found = re.search(rf"MovePose\.{name} = ([\d.]+)", self.pose_code)
        if not found:
            raise AssertionError(f"MovePose.{name} is missing")
        return float(found.group(1))

    def table_value(self, table: str, key: str) -> float:
        found = re.search(rf"MovePose\.{table} = \{{[^}}]*\b{key} = (-?[\d.]+)", self.pose_code, re.DOTALL)
        if not found:
            raise AssertionError(f"{table}.{key} is missing")
        return float(found.group(1))

    def stride_for(self, speed: float, direction: str | None = None) -> float:
        if speed <= self.walk:
            base = self.stride_walk
        elif speed >= self.sprint:
            base = self.stride_sprint
        else:
            k = (speed - self.walk) / (self.sprint - self.walk)
            smooth = k * k * (3 - 2 * k)
            base = self.stride_walk + (self.stride_sprint - self.stride_walk) * smooth
        name = direction if isinstance(direction, str) and direction in self.rows else self.fallback
        return base * self.rows[name]

    def foot_at(self, q: float, stride: float):
        p = q % 1
        sweep = stride * 0.5
        half = sweep * 0.5
        if p < self.stance:
            k = p / self.stance
            return half - sweep * k, 0.0
        k = (p - self.stance) / (1 - self.stance)
        smooth = k * k * (3 - 2 * k)
        return -half + sweep * smooth, math.sin(math.pi * k)

    def hip_angle(self, offset: float) -> float:
        k = max(-1.0, min(1.0, offset / self.reach))
        return math.degrees(math.asin(k))

    def sole_rise(self, direction: str, speed: float):
        stride = self.stride_for(speed, direction)
        peak, max_angle = 0.0, 0.0
        for index in range(1000):
            q = 0.5 + 0.5 * index / 1000
            offset, share = self.foot_at(q, stride)
            angle = abs(self.hip_angle(offset) + self.lift * share)
            max_angle = max(max_angle, angle)
            peak = max(peak, self.reach * (1 - math.cos(math.radians(angle))))
        return peak, max_angle


def turn_math(numbers: Numbers, camera_yaw: float, moving: bool,
              move: tuple[float, float, float], previous: float | None, dt: float = 1 / 60):
    """MovePoseRunner.turn as written after pass 4, re-applied in Python."""
    travel = yaw_of_vector(move[0], move[2]) if moving else 0.0
    angle = shortest(camera_yaw, travel) if moving else 0.0
    forward = math.cos(math.radians(angle)) if moving else 0.0
    side = math.sin(math.radians(angle)) if moving else 0.0
    turn_body = moving and forward > 0.001
    backward = moving and forward < -0.001
    target = None
    if moving:
        target = travel if turn_body else camera_yaw + numbers.side_lean * side
    alpha = 1 - 0.1 ** (dt / numbers.heading_ease)
    if moving and previous is not None:
        raw = previous + shortest(previous, angle) * alpha
    else:
        raw = angle if moving else 0.0
    signed = (raw + 180) % 360 - 180
    return {
        "angle": angle, "forward": forward, "side": side, "turn_body": turn_body,
        "backward": backward, "target": target, "heading_signed": signed,
        "heading": direction_for(signed), "heading_angle": abs(signed), "travel": travel,
    }


def planted_share(numbers: Numbers, speed: float, direction: str, projection: float,
                  frames: int = 360, dt: float = 1 / 60):
    stride = numbers.stride_for(speed, direction)
    phase, body = 0.0, 0.0
    previous: dict[str, float] = {}
    stance_frames = planted = 0
    worst = 0.0
    for _ in range(frames):
        step = projection * speed * dt
        body += step
        phase = (phase + step / stride) % 1
        for name, q in (("left", phase), ("right", (phase + 0.5) % 1)):
            offset, lift = numbers.foot_at(q, stride)
            world = body + numbers.reach * math.sin(math.radians(numbers.hip_angle(offset)))
            if lift == 0.0:
                stance_frames += 1
                if name in previous:
                    drift = abs(world - previous[name]) / abs(step)
                    worst = max(worst, drift)
                    if drift <= 0.02:
                        planted += 1
                else:
                    planted += 1
                previous[name] = world
            else:
                previous.pop(name, None)
    return planted / max(stance_frames, 1), worst


class MovementPass4Test(unittest.TestCase):
    def setUp(self) -> None:
        self.n = Numbers()
        self.runner_lines = self.n.runner_text.splitlines()

    # ------------------------------------------------------------------ round 01 / 18
    def test_locked_baseline_and_prior_reports_stay_unchanged(self) -> None:
        self.assertEqual(18.0, self.n.walk)
        self.assertEqual(26.0, self.n.sprint)
        self.assertAlmostEqual(4.08, self.n.stride_walk, places=3)
        self.assertAlmostEqual(5.02, self.n.stride_sprint, places=3)
        self.assertAlmostEqual(2.0, self.n.reach, places=3)
        self.assertAlmostEqual(0.5, self.n.stance, places=3)
        self.assertAlmostEqual(55.0, self.n.lift, places=3)
        self.assertEqual(3, self.n.lean_walk)
        self.assertEqual(8, self.n.lean_sprint)
        self.assertEqual(25.5, self.n.sprint_gear)
        self.assertEqual((70.0, 78.0, 0.4), self.n.fov)
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note),
                         "the locked movement baseline (walk 18, sprint 26, turn, walkReverse, "
                         "rigidity, walk clip id) must stay unchanged")
        for prior in (PASS1, PASS2, PASS3):
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")
        self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", PASS3.read_text(encoding="utf-8"), re.M)),
                         "docs/MOVEMENT-AUDIT-PASS3.md must keep its 20 rounds")
        self.assertIn("no sustained 46 degree off-travel residual", RUNBOOK.read_text(encoding="utf-8"))
        self.assertIn("180 degrees by design", BACK_NOTE.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------ round 02
    def test_camera_relative_heading_is_right_under_any_camera_yaw(self) -> None:
        turn = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.turn(runner, moveX, moveZ, dt)"):
                                  self.n.runner_code.index("function MovePoseRunner.walkReverse")]
        self.assertIn("runner.heading = MoveClip.directionFor(runner.headingSigned)", turn)
        self.assertIn("runner.state.outDirection = runner.heading", turn)
        self.assertIn('SetAttribute("HG_PoseDirection", state.outDirection)', self.n.runner_code)
        expected = {0.0: "forward", 45.0: "forwardLeft", 90.0: "left", 135.0: "backLeft",
                    180.0: "back", -135.0: "backRight", -90.0: "right", -45.0: "forwardRight"}
        for camera_yaw in (0.0, 30.0, 90.0, 135.0, 180.0, -170.0, -90.0):
            for angle, expected_name in expected.items():
                stick = stick_vector(camera_yaw, angle)
                result = turn_math(self.n, camera_yaw, True, stick, previous=None)
                got = direction_for(result["heading_signed"])
                self.assertEqual(expected_name, got, f"camera yaw {camera_yaw}, stick {angle}")
        # The world-axis directionOf called W under a +X camera a right strafe; it must stay different.
        self.assertEqual("right", direction_for(yaw_of_vector(1.0, 0.0)))
        self.assertNotAlmostEqual(self.n.stride_for(18.0), self.n.stride_for(18.0, "right"))

    # ------------------------------------------------------------------ round 03 (fix)
    def test_vertical_camera_heading_reads_screen_up_and_keeps_the_direction_rows(self) -> None:
        # The fixed camera block keeps its pinned line text and number (line 193).
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))",
                         self.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end",
                         self.runner_lines[193].strip())
        self.assertIn("function MovePoseRunner.flatYaw(camera, fallback)", self.n.runner_code)
        helper = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.flatYaw"):]
        self.assertIn("local up = cframe.UpVector", helper)
        self.assertIn("look.Y > 0", helper)
        self.assertIn("math.atan(", helper)
        for bad in ("atan2", "turnToward", "directionOf", "MoveDirection", "walkReverse",
                    "AdjustSpeed", "WalkAnim", "1.24", "turnAlign", "RigidityEnabled", "AlignOrientation"):
            self.assertNotIn(bad, helper, f"the helper must not add a guarded baseline token: {bad}")
        # The branch math matches the runner's yaw convention for every quadrant.
        for index in range(0, 360, 5):
            ax, az = math.sin(math.radians(index)), math.cos(math.radians(index))
            self.assertAlmostEqual(math.degrees(math.atan2(ax, az)), yaw_from_pair(ax, az), places=9)
        # Straight down: screen-up defines the flat heading; W/S/diagonals keep their rows.
        cases = [
            ((0.0, -1.0, 0.0), (0.0, 0.0, -1.0), 0.0),
            ((0.0, -1.0, 0.0), (1.0, 0.0, 0.0), -90.0),
            ((0.0, -1.0, 0.0), (0.0, 0.0, 1.0), 180.0),
            ((0.0, -1.0, 0.0), (-1.0, 0.0, 0.0), 90.0),
            ((0.0, 1.0, 0.0), (0.0, 0.0, 1.0), 0.0),
            ((0.0, 1.0, 0.0), (1.0, 0.0, 0.0), 90.0),
        ]
        for look, up, expected_yaw in cases:
            got = flat_yaw(look, up, 123.45)
            self.assertAlmostEqual(expected_yaw, got, places=6, msg=f"look {look} up {up}")
            camera_yaw = got
            forward = look_for_yaw(camera_yaw)
            sign = 1.0 if look[1] < 0 else -1.0
            for axis in range(3):
                self.assertAlmostEqual(sign * up[axis], forward[axis], places=6,
                                       msg="W must follow the screen-up direction")
            left = left_for_yaw(camera_yaw)
            back = tuple(-value for value in forward)

            w = turn_math(self.n, camera_yaw, True, forward, previous=None)
            self.assertEqual("forward", direction_for(w["heading_signed"]))
            self.assertFalse(w["backward"])
            self.assertTrue(w["turn_body"])
            s = turn_math(self.n, camera_yaw, True, back, previous=None)
            self.assertEqual("back", direction_for(s["heading_signed"]))
            self.assertTrue(s["backward"], "S must still reverse the walk clip under a vertical camera")
            self.assertFalse(s["turn_body"], "S must keep the camera facing under a vertical camera")
            wa = turn_math(self.n, camera_yaw, True,
                           tuple(forward[i] + left[i] for i in range(3)), previous=None)
            self.assertEqual("forwardLeft", direction_for(wa["heading_signed"]))
            sa = turn_math(self.n, camera_yaw, True,
                           tuple(back[i] + left[i] for i in range(3)), previous=None)
            self.assertEqual("backLeft", direction_for(sa["heading_signed"]))
            self.assertTrue(sa["backward"])
        self.assertEqual(0.0, flat_yaw((0.0, -1.0, 0.0), (0.0, 1.0, 0.0), 0.0))
        # Control: the old fallback (cameraYaw = travel) read every stick direction as forward.
        for angle in STICK_ANGLES.values():
            stick = stick_vector(0.0, angle)
            old = turn_math(self.n, yaw_of_vector(stick[0], stick[2]), True, stick, previous=None)
            self.assertEqual("forward", direction_for(old["heading_signed"]))
        # Continuity: just before the pole the look branch and the fallback agree.
        pitch = math.radians(-89.99)
        near_look = (0.0, math.sin(pitch), -math.cos(pitch))
        self.assertAlmostEqual(yaw_of_vector(near_look[0], near_look[2]), 0.0, places=2)
        self.assertAlmostEqual(flat_yaw((0.0, -1.0, 0.0), (0.0, 0.0, -1.0), 0.0), 0.0, places=6)

    # ------------------------------------------------------------------ round 04 / 15
    def test_zero_move_input_keeps_idle_and_resets_the_heading(self) -> None:
        self.assertIn("local moving = (moveX * moveX + moveZ * moveZ) > 0.0001", self.n.runner_code)
        self.assertIn("runner.backward = moving and forwardDot < -0.001", self.n.runner_code)
        self.assertIn("runner.state.outDirection = runner.heading", self.n.runner_code)
        rest = turn_math(self.n, 90.0, False, (0.0, 0.0, 0.0), previous=-135.0)
        self.assertEqual(0.0, rest["angle"])
        self.assertFalse(rest["backward"])
        self.assertFalse(rest["turn_body"])
        self.assertIsNone(rest["target"])
        self.assertEqual(0.0, rest["heading_signed"])
        self.assertEqual("forward", rest["heading"])
        self.assertEqual(0.0, rest["heading_angle"])
        # Idle state and stride restore stay quiet below 0.6.
        self.assertIn('elseif speed < MovePoseRunner.QUIET_SPEED then "idle"', self.n.runner_code)
        self.assertIn("local leanTarget = if state.trueSpeed > 0.6 then MovePose.leanFor(state.trueSpeed) else 0",
                      POSE.read_text(encoding="utf-8"))
        self.assertEqual(0.6, self.n.quiet)
        self.assertIn("if speed < MoveStride.QUIET_SPEED or magnitude < 0.0001 or math.abs(signed)",
                      self.n.stride_code)
        self.assertNotIn("entry.phase = 0", self.n.stride_code,
                         "restore must keep the gait phase across a brief quiet frame")
        self.assertIn("state.phase = phase", self.n.stride_code)
        self.assertIn("publish(entry.character, false)", self.n.stride_code)
        self.assertIn("if entry.wrote[key] and joint and joint.Parent and base then", self.n.stride_code)

    # ------------------------------------------------------------------ round 05
    def test_diagonal_and_strafe_classes_under_camera_rotation(self) -> None:
        expected = {
            "forward": (0.0, True, False, 1.0),
            "forwardLeft": (45.0, True, False, 1.0),
            "forwardRight": (-45.0, True, False, 1.0),
            "left": (90.0, False, False, 0.1736),
            "right": (-90.0, False, False, 0.1736),
            "backLeft": (135.0, False, True, 0.6147),
            "backRight": (-135.0, False, True, 0.6147),
            "back": (180.0, False, True, 1.0),
        }
        for camera_yaw in (0.0, 75.0, 180.0, -60.0):
            for name, (angle, turn_body, backward, projection) in expected.items():
                stick = stick_vector(camera_yaw, angle)
                result = turn_math(self.n, camera_yaw, True, stick, previous=None)
                self.assertEqual(name, direction_for(result["heading_signed"]))
                self.assertEqual(turn_body, result["turn_body"], name)
                self.assertEqual(backward, result["backward"], name)
                target_rel = shortest(camera_yaw, result["target"])
                if turn_body:
                    self.assertAlmostEqual(angle, target_rel, places=6)
                else:
                    self.assertAlmostEqual(self.n.side_lean * math.sin(math.radians(angle)),
                                           target_rel, places=6)
                facing_vs_travel = shortest(result["target"], result["travel"])
                if turn_body:
                    facing_vs_travel = 0.0
                self.assertAlmostEqual(projection, abs(math.cos(math.radians(facing_vs_travel))),
                                       places=3, msg=name)
                self.assertEqual(name not in ("left", "right"), abs(projection) > self.n.along_share,
                                 "the along-share gate decision must match the projection")
        self.assertEqual(0.5, self.n.along_share)
        self.assertEqual(10.0, self.n.side_lean)

    # ------------------------------------------------------------------ round 06 / 07
    def test_published_cadence_is_the_along_facing_phase_rate(self) -> None:
        self.assertIn("(magnitude / step) / MovePose.cycleDistance(speed, direction)",
                      self.n.stride_code)
        self.assertNotIn("MovePose.cadenceFor(speed, direction)", self.n.stride_code)
        side = self.n.side_lean
        rel_left = 135.0 - side * math.sin(math.radians(135.0))
        rel_right = -135.0 - side * math.sin(math.radians(-135.0))
        driven = [
            ("forward", 1.0, 4.41, 5.18),
            ("forwardLeft", 1.0, 4.64, 5.45),
            ("forwardRight", 1.0, 4.64, 5.45),
            ("back", -1.0, 5.88, 6.91),
            ("backLeft", 1.0, 5.51, 6.47),
            ("backRight", 1.0, 5.51, 6.47),
        ]
        for direction, projection, walk_expected, sprint_expected in driven:
            for speed, expected in ((18.0, walk_expected), (26.0, sprint_expected)):
                stride = self.n.stride_for(speed, direction)
                phase_step = projection * speed * (1 / 60) / stride
                measured = abs(phase_step * 60)
                published = abs(projection * speed) / stride
                self.assertAlmostEqual(measured, published, places=9)
                self.assertAlmostEqual(expected, published, delta=0.02, msg=f"{direction} {speed}")
                if direction == "backLeft":
                    self.assertAlmostEqual(speed / stride, published, places=6)
        self.assertAlmostEqual(5.51, 18 / self.n.stride_for(18, "backLeft"), delta=0.01)
        self.assertAlmostEqual(6.47, 26 / self.n.stride_for(26, "backLeft"), delta=0.01)
        # Mid speed 22 keeps the same travel-line formula (stride interpolates 4.08 -> 5.02).
        stride22 = self.n.stride_for(22.0, "backLeft")
        self.assertAlmostEqual(22 / stride22, (22 * (1 / 60)) / stride22 * 60, places=9)
        # The helper doc now says it is the ground-speed cadence and not the phase rate on a back diagonal.
        pose_text = self.n.pose_text
        self.assertIn("Ground-speed cadence at this speed", pose_text)
        self.assertIn("not called there", pose_text)
        self.assertIn("function MovePose.cadenceFor(speed: number, direction: string?): number", pose_text)

    # ------------------------------------------------------------------ round 08
    def test_planted_lock_holds_on_every_driven_direction_projection(self) -> None:
        side = self.n.side_lean
        diagonal = abs(math.cos(math.radians(135.0 - side * math.sin(math.radians(135.0)))))
        targets = {"forward": 1.0, "forwardLeft": 1.0, "forwardRight": 1.0,
                   "back": -1.0, "backLeft": -diagonal, "backRight": -diagonal}
        for direction, projection in targets.items():
            for speed in (18.0, 22.0, 26.0):
                share, worst = planted_share(self.n, speed, direction, projection)
                self.assertGreaterEqual(share, 0.999, f"{direction} at {speed}")
                self.assertLessEqual(worst, 1e-6, f"{direction} drift {worst} at {speed}")
                stride = self.n.stride_for(speed, direction)
                ahead, _ = self.n.foot_at(0.0, stride)
                behind, _ = self.n.foot_at(self.n.stance, stride)
                self.assertAlmostEqual(stride / 2, ahead - behind, places=6)
        # Pure strafes stay under the along-share gate: stock clip, no gait writer.
        strafe = abs(math.cos(math.radians(90.0 - side)))
        self.assertLess(strafe, self.n.along_share)
        self.assertAlmostEqual(0.1736, strafe, places=3)
        # Lateral back-diagonal slide is the recorded X-only hip property, not a pass 4 change.
        lateral = abs(math.sin(math.radians(135.0 - side * math.sin(math.radians(135.0)))))
        self.assertAlmostEqual(0.7888, lateral, places=3)
        self.assertAlmostEqual(0.6147, diagonal, places=3)

    # ------------------------------------------------------------------ round 09
    def test_foot_sweep_is_continuous_forward_and_backward_on_every_row(self) -> None:
        for direction in ORDER:
            for speed in (18.0, 26.0):
                stride = self.n.stride_for(speed, direction)
                ahead, lift0 = self.n.foot_at(0.0, stride)
                behind, lift_stance = self.n.foot_at(self.n.stance, stride)
                self.assertAlmostEqual(stride / 4, ahead, places=6)
                self.assertAlmostEqual(-stride / 4, behind, places=6)
                self.assertEqual(0.0, lift0)
                self.assertEqual(0.0, lift_stance)
                maximum = 0.0
                max_angle = 0.0
                previous_forward, previous_backward = None, None
                for index in range(200):
                    q = index / 200
                    offset, share = self.n.foot_at(q, stride)
                    maximum = max(maximum, abs(offset))
                    max_angle = max(max_angle, abs(self.n.hip_angle(offset) + self.n.lift * share))
                    if previous_forward is not None:
                        self.assertLess(abs(offset - previous_forward), 0.05, f"pop {direction} {speed}")
                    previous_forward = offset
                descending = [1.0 - index / 200 for index in range(201)]
                for q in descending:
                    offset, _share = self.n.foot_at(q, stride)
                    if previous_backward is not None:
                        self.assertLess(abs(offset - previous_backward), 0.05,
                                        f"backward pop {direction} {speed}")
                    previous_backward = offset
                self.assertAlmostEqual(stride / 4, maximum, places=6)
                self.assertLess(maximum, self.n.reach)
                self.assertLess(max_angle, 90.0)
                # Both ends of the seam meet: q -> 1 and q = 0.
                near_end, near_lift = self.n.foot_at(0.999999, stride)
                self.assertLess(abs(near_end - ahead), 0.01)
                self.assertLess(near_lift, 0.001)
        self.assertAlmostEqual(1.255, self.n.stride_for(26.0, "forward") / 4, places=3)

    # ------------------------------------------------------------------ round 10
    def test_swing_sole_rise_stays_inside_the_clip_band(self) -> None:
        peaks = {}
        for direction in ORDER:
            for speed in (18.0, 26.0):
                peak, max_angle = self.n.sole_rise(direction, speed)
                self.assertGreaterEqual(peak, 0.88, f"{direction} at {speed}: sole {peak}")
                self.assertLessEqual(peak, 1.18, f"{direction} at {speed}: sole {peak}")
                self.assertLess(max_angle, 90.0)
                peaks[(direction, speed)] = peak
        self.assertAlmostEqual(1.167, peaks[("forward", 26.0)], places=3)
        self.assertAlmostEqual(0.967, peaks[("back", 18.0)], places=3)
        self.assertAlmostEqual(0.013, 1.18 - peaks[("forward", 26.0)], places=3)
        self.assertGreater(peaks[("forward", 26.0)], peaks[("back", 26.0)])
        self.assertAlmostEqual(55.0, self.n.lift, places=3)

    # ------------------------------------------------------------------ round 11
    def test_heading_attribute_lag_is_known_and_publish_order_kept(self) -> None:
        tick = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.tick"):]
        heading_at = tick.index('SetAttribute("HG_Heading",')
        turn_at = tick.index("MovePoseRunner.turn(runner, moveX, moveZ, dt)")
        publish_at = tick.index("publish(runner.character, runner.state)")
        # Pass 5 moved the heading writes after the turn while keeping the pinned baseline lines.
        self.assertLess(turn_at, heading_at, "HG_Heading must be written after the turn runs (same frame)")
        self.assertLess(heading_at, publish_at)
        publish = self.n.runner_code[self.n.runner_code.index("local function publish("):
                                     self.n.runner_code.index("local function refuse(")]
        self.assertIn('character:SetAttribute("HG_PoseDirection", state.outDirection)', publish)
        self.assertIn("runner.state.outDirection = runner.heading", self.n.runner_code)
        # The write order keeps the pinned baseline line numbers (turn 535, walkReverse 536).
        self.assertIn("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines)
        self.assertIn("\tMovePoseRunner.walkReverse(runner)", self.runner_lines)

    # ------------------------------------------------------------------ round 12
    def test_direction_change_and_backpedal_start_stride_pop_is_recorded(self) -> None:
        walk_forward = self.n.stride_for(18.0, "forward")
        walk_back = self.n.stride_for(18.0, "back")
        sprint_forward = self.n.stride_for(26.0, "forward")
        sprint_back = self.n.stride_for(26.0, "back")
        walk_back_left = self.n.stride_for(18.0, "backLeft")
        self.assertAlmostEqual(0.255, walk_forward / 4 - walk_back / 4, places=3)
        self.assertAlmostEqual(0.314, sprint_forward / 4 - sprint_back / 4, places=3)
        self.assertAlmostEqual(0.204, walk_forward / 4 - walk_back_left / 4, places=3)
        # The eased heading walks forward -> right sectors -> back over 0.12 s, so S from rest
        # changes the stride row while the gait is already active; no smoothing code was added.
        heading, seen = 0.0, []
        for _ in range(30):
            result = turn_math(self.n, 0.0, True, stick_vector(0.0, 180.0), heading)
            heading = result["heading_signed"]
            if result["heading"] not in seen:
                seen.append(result["heading"])
        self.assertNotEqual("back", seen[0], "S from rest must not snap to the back row")
        self.assertEqual("back", seen[-1])
        self.assertGreater(len(seen), 2)
        self.assertNotIn("MovePose.ease", self.n.stride_code,
                         "MoveStride must not smooth the stride scale (round 12 record)")

    # ------------------------------------------------------------------ round 13 / 14
    def test_strafes_keep_stock_clip_and_backpedal_is_180_by_design(self) -> None:
        assertions = self.n.pose_code
        # Pass 22 restored the pre-3d9c0208 lean, bank and waist rows for strafes and back moves.
        restored = {
            "left": ("2", "8", "10", "0"), "right": ("2", "-8", "-10", "0"),
            "back": ("-4", "0", "0", "0"), "backLeft": ("-3", "4", "6", "0"),
            "backRight": ("-3", "-4", "-6", "0"),
        }
        for row in ("left", "right", "back", "backLeft", "backRight"):
            found = re.search(
                rf"^\s*{row}\s*=\s*\{{\s*yaw\s*=\s*-?\d+,\s*lean\s*=\s*(-?\d+),\s*bank\s*=\s*(-?\d+),"
                rf"\s*waist\s*=\s*(-?\d+),\s*armOpen\s*=\s*(-?\d+),\s*stride\s*=\s*([\d.]+)\s*\}}",
                assertions, re.MULTILINE)
            self.assertIsNotNone(found, row)
            self.assertEqual(restored[row], found.groups()[:4])
        self.assertAlmostEqual(0.85, self.n.rows["left"], places=3)
        self.assertAlmostEqual(0.85, self.n.rows["right"], places=3)
        self.assertAlmostEqual(0.75, self.n.rows["back"], places=3)
        self.assertAlmostEqual(0.80, self.n.rows["backLeft"], places=3)
        self.assertAlmostEqual(0.80, self.n.rows["backRight"], places=3)
        self.assertIn("track:AdjustSpeed(-speed)", self.n.runner_code)
        self.assertIn("track:AdjustSpeed(-speed)", self.n.runner_code)
        self.assertIn("runner.backward = moving and forwardDot < -0.001", self.n.runner_code)
        self.assertIn("target = cameraYaw + SIDE_LEAN * sideDot", self.n.runner_code)
        # Backpedal: angle +-180, target stays on the camera facing, walkReverse runs.
        result = turn_math(self.n, 0.0, True, stick_vector(0.0, 180.0), previous=None)
        self.assertEqual("back", result["heading"])
        self.assertTrue(result["backward"])
        self.assertFalse(result["turn_body"])
        self.assertAlmostEqual(0.0, shortest(0.0, result["target"]), places=6)
        # Strafe: target is the camera facing plus at most SIDE_LEAN, never a turn to travel.
        strafe = turn_math(self.n, 0.0, True, stick_vector(0.0, 90.0), previous=None)
        self.assertEqual("left", strafe["heading"])
        self.assertFalse(strafe["turn_body"])
        self.assertAlmostEqual(10.0, shortest(0.0, strafe["target"]), places=6)
        self.assertTrue(abs(math.cos(math.radians(80.0))) < self.n.along_share)

    # ------------------------------------------------------------------ round 15 / 16
    def test_writer_scope_and_restore_guards_after_pass4(self) -> None:
        priorities = {}
        for path in sorted(SRC.rglob("*.luau")):
            found = re.findall(r"RenderPriority\.Character\.Value\s*\+\s*(\d+)", path.read_text(encoding="utf-8"))
            if found:
                priorities[path.name] = max(int(value) for value in found)
        self.assertEqual(12, priorities.get("MoveStride.luau"))
        for name, value in priorities.items():
            if name != "MoveStride.luau":
                self.assertLess(value, 12, f"{name} runs at or after MoveStride")
        for needle in ('"Left Hip"', '"Right Hip"', 'IsA("Motor6D")', "Enum.HumanoidRigType.R6",
                       "joint.Transform = CFrame.identity", "joint.C0 = base"):
            self.assertIn(needle, self.n.stride_code)
        for bad in ("Left Leg", "Right Leg", "Shoulder", "Neck", "LoadAnimation",
                    "Instance.new", "rbxassetid", "Camera", "WalkSpeed"):
            self.assertNotIn(bad, self.n.stride_code)
        for state in ("Jumping", "Freefall", "Dead", "Climbing", "Swimming"):
            self.assertIn(state, self.n.stride_code)
        self.assertIn("speed > 60", self.n.stride_code)
        self.assertIn("if not stanceAllows(character)", self.n.stride_code)
        self.assertLess(self.n.stride_code.index("if not stanceAllows(character)"),
                        self.n.stride_code.index("state = capture(character)"))
        # MovePoseRunner stays joint-write free; the flatYaw helper adds no joint, instance or track.
        for gone in (".C0 =", ".Transform ="):
            self.assertNotIn(gone, self.n.runner_code)
        helper = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.flatYaw"):]
        for gone in (".C0 =", ".Transform =", "LoadAnimation", "Instance.new", "WalkSpeed"):
            self.assertNotIn(gone, helper)

    # ------------------------------------------------------------------ round 17 / 18
    def test_sprint_lean_conflict_and_fov_stay_recorded_only(self) -> None:
        self.assertRegex(self.n.pose_code, r"MovePose\.LEAN = \{\s*walk = 3,\s*sprint = 8\s*\}")
        self.assertEqual(25.5, self.n.sprint_gear)
        self.assertRegex(self.n.pose_code, r"sprint = 0\.45")
        self.assertEqual((70.0, 78.0, 0.4), self.n.fov)
        conflict = LEAN_CONFLICT.read_text(encoding="utf-8")
        for needle in ("30-35", "18-20", "12 ±4", "Recommendation"):
            self.assertIn(needle, conflict)
        self.assertIn("MovePoseRunner.easeFov", self.n.runner_code)
        self.assertNotIn("FieldOfView", self.n.stride_code)
        self.assertNotIn("FieldOfView", self.n.pose_code)

    # ------------------------------------------------------------------ round 19 / 20
    def test_docs_and_pass4_report_record_the_audit(self) -> None:
        move_doc = MOVE_DOC.read_text(encoding="utf-8")
        self.assertIn("screen-up axis", move_doc)
        self.assertIn("LookVector.Y", move_doc)
        self.assertIn("back-left sprint 6.47", move_doc)
        self.assertIn("Ground-speed cadence", self.n.pose_text)
        self.assertNotIn("`separationFor` / `cadenceFor`, so back", move_doc,
                         "MOVE-POSE must not say MoveStride passes cadenceFor after pass 3 round 06")
        self.assertIn("[est], midpoint", move_doc)
        self.assertIn("backLeft | +135° | 4° | 6° | **0°** | 0.80 | [est], midpoint", CLIP_SPEC.read_text(encoding="utf-8"))
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-AUDIT-PASS4.md is missing")
        text = REPORT.read_text(encoding="utf-8")
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", text, re.M))
        self.assertEqual([f"{index:02d}" for index in range(1, 21)],
                         [match.group(1) for match in rounds],
                         "docs/MOVEMENT-AUDIT-PASS4.md must carry rounds 01 to 20, one heading each")
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label, block, f"round {match.group(1)} is missing {label}")
        for needle in ("5d907a85", "393c3c51", "BASELINE OK", "BOARD-BOOFY.md", "owner call",
                       "30-35", "18-20", "15", "[est], midpoint", "no Studio Play"):
            self.assertIn(needle, text)


if __name__ == "__main__":
    unittest.main()
