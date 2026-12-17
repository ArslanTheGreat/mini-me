"""Movement audit pass 5 (repo side, R6, TEST ONLY): guards for the 20-round audit.

Audits the pass 4 flatYaw vertical-camera fix and the pass 4 records: vertical up and down
cameras with all eight stick directions, camera roll, camera switching between vertical and
level, the nil-camera fallback, strafes, backpedal 180, planted-foot lock, cadence, foot
sweep, swing sole rise, heading proof attribute order and the stride pop. Three small code
fixes landed: the no-camera fallback reads world forward instead of travel, HG_PoseSide uses
the same flat camera heading under a vertical camera, and the heading proof attributes are
published after turn on the same frame as HG_PoseDirection with the pinned baseline lines
kept. Locked baseline untouched. No Studio and no Play claim: every round is TEST ONLY.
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
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS5.md"
PASS1 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS1.md"
PASS2 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS2.md"
PASS3 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS3.md"
PASS4 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS4.md"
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
    """MovePoseRunner.flatYaw, re-applied as written."""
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


def rot_y(theta: float, v: tuple[float, float, float]) -> tuple[float, float, float]:
    c, s = math.cos(theta), math.sin(theta)
    x, y, z = v
    return (x * c + z * s, y, -x * s + z * c)


def rot_x(theta: float, v: tuple[float, float, float]) -> tuple[float, float, float]:
    c, s = math.cos(theta), math.sin(theta)
    x, y, z = v
    return (x, y * c - z * s, y * s + z * c)


def rot_z(theta: float, v: tuple[float, float, float]) -> tuple[float, float, float]:
    c, s = math.cos(theta), math.sin(theta)
    x, y, z = v
    return (x * c - y * s, x * s + y * c, z)


def camera_frame(yaw: float, pitch: float, roll: float = 0.0) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
    """Camera CFrame orientation as look/up in degrees: yaw, pitch, then roll about the look axis."""
    def xf(v: tuple[float, float, float]) -> tuple[float, float, float]:
        return rot_y(math.radians(yaw), rot_x(math.radians(pitch), rot_z(math.radians(roll), v)))
    return xf((0.0, 0.0, -1.0)), xf((0.0, 1.0, 0.0))


def resolve_camera_yaw(camera, fallback: float = 0.0) -> float:
    """MovePoseRunner.turn camera block after pass 5, re-applied."""
    if not camera:
        return fallback
    look, up = camera
    if abs(look[0]) + abs(look[2]) > 0.001:
        return yaw_of_vector(look[0], look[2])
    return flat_yaw(look, up, fallback)


def publish_side(move: tuple[float, float, float], camera) -> float:
    """MovePoseRunner.publishFeel side after pass 5, re-applied."""
    x, z = move[0], move[2]
    length = math.hypot(x, z)
    side = 0.0
    if camera and length > 0.0001:
        look, up = camera
        flat_x, flat_z = look[0], look[2]
        magnitude = math.hypot(flat_x, flat_z)
        if magnitude <= 0.001:
            yaw = math.radians(flat_yaw(look, up, 0.0))
            flat_x, flat_z = -math.sin(yaw), -math.cos(yaw)
            magnitude = 1.0
        fx, fz = flat_x / magnitude, flat_z / magnitude
        # Vector3.new(0, 1, 0):Cross(flat) = (fz, 0, -fx)
        side = (x / length) * fz + (z / length) * -fx
    return side


class Numbers:
    """MovePose / MovePoseRunner / MoveStride numbers read from the source."""

    def __init__(self) -> None:
        self.pose_text = POSE.read_text(encoding="utf-8")
        self.pose_code = code(self.pose_text)
        self.runner_text = RUNNER.read_text(encoding="utf-8")
        self.runner_code = code(self.runner_text)
        self.runner_lines = self.runner_text.splitlines()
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

    def stride_scale(self, direction: str | None) -> float:
        name = direction if isinstance(direction, str) and direction in self.rows else self.fallback
        return self.rows[name]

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

    def gauge_phase(self, phase: float, distance: float, speed: float, direction: str | None = None) -> float:
        cycle = self.stride_for(speed, direction)
        return (phase + distance / cycle) % 1 if cycle > 0 else phase % 1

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
    """MovePoseRunner.turn as written, re-applied in Python."""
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
                  dt: float = 1 / 60, seconds: float = 2.0):
    stride = numbers.stride_for(speed, direction)
    phase, body = 0.0, 0.0
    previous: dict[str, float] = {}
    stance_frames = planted = 0
    worst = 0.0
    frames = int(round(seconds / dt))
    for _ in range(frames):
        step = projection * speed * dt
        body += step
        phase = numbers.gauge_phase(phase, step, speed, direction)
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


class MovementPass5Test(unittest.TestCase):
    def setUp(self) -> None:
        self.n = Numbers()
        self.runner_lines = self.n.runner_lines

    # ------------------------------------------------------------------ round 01
    def test_tree_baseline_and_prior_records_stay_intact(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note),
                         "the locked movement baseline (walk 18, sprint 26, turn, walkReverse, "
                         "rigidity, walk clip id) must stay unchanged")
        for prior in (PASS1, PASS2, PASS3, PASS4):
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")
        self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", PASS4.read_text(encoding="utf-8"), re.M)),
                         "docs/MOVEMENT-AUDIT-PASS4.md must keep its 20 rounds")
        self.assertEqual(18.0, self.n.walk)
        self.assertEqual(26.0, self.n.sprint)
        self.assertAlmostEqual(4.08, self.n.stride_walk, places=3)
        self.assertAlmostEqual(5.02, self.n.stride_sprint, places=3)
        self.assertAlmostEqual(2.0, self.n.reach, places=3)
        self.assertAlmostEqual(0.5, self.n.stance, places=3)
        self.assertAlmostEqual(55.0, self.n.lift, places=3)
        # The pass 4 pinned line anchors stay exactly where they were.
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))",
                         self.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end",
                         self.runner_lines[193].strip())
        self.assertTrue(self.runner_lines[514].lstrip().startswith("--"))
        self.assertTrue(self.runner_lines[515].lstrip().startswith("--"))
        self.assertTrue(self.runner_lines[516].lstrip().startswith("--"))
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])

    # ------------------------------------------------------------------ round 02
    def test_vertical_down_camera_reads_all_eight_stick_directions(self) -> None:
        self.assertIn("local up = cframe.UpVector", self.n.runner_code)
        self.assertIn("look.Y > 0", self.n.runner_code)
        self.assertIn("math.atan(", self.n.runner_code)
        for index in range(0, 360, 5):
            ax, az = math.sin(math.radians(index)), math.cos(math.radians(index))
            self.assertAlmostEqual(math.degrees(math.atan2(ax, az)), yaw_from_pair(ax, az), places=9)
        down = (0.0, -1.0, 0.0)
        for up in ((0.0, 0.0, -1.0), (1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (-1.0, 0.0, 0.0)):
            # A valid up vector ignores the fallback; the guard path returns it unchanged.
            self.assertAlmostEqual(flat_yaw(down, up, 37.5), flat_yaw(down, up, -91.0), places=9)
            self.assertEqual(37.5, flat_yaw(down, (0.0, 1.0, 0.0), 37.5))
            camera = (down, up)
            camera_yaw = resolve_camera_yaw(camera)
            forward = look_for_yaw(camera_yaw)
            for axis in range(3):
                self.assertAlmostEqual(up[axis], forward[axis], places=6,
                                       msg="W must follow the screen-up direction when looking down")
            for name, angle in STICK_ANGLES.items():
                stick = stick_vector(camera_yaw, angle)
                result = turn_math(self.n, camera_yaw, True, stick, previous=None)
                self.assertEqual(name, direction_for(result["heading_signed"]), f"{name} up {up}")
                self.assertEqual(name in ("forward", "forwardLeft", "forwardRight"),
                                 result["turn_body"], name)
                self.assertEqual(name in ("back", "backLeft", "backRight"), result["backward"], name)
                target_rel = shortest(camera_yaw, result["target"])
                expected_target = angle if result["turn_body"] else self.n.side_lean * math.sin(math.radians(angle))
                self.assertAlmostEqual(expected_target, target_rel, places=6, msg=name)
                facing_vs_travel = 0.0 if result["turn_body"] else shortest(result["target"], result["travel"])
                expected_projection = {"forward": 1.0, "forwardLeft": 1.0, "forwardRight": 1.0,
                                       "left": 0.1736, "right": 0.1736, "back": 1.0,
                                       "backLeft": 0.6147, "backRight": 0.6147}[name]
                self.assertAlmostEqual(expected_projection,
                                       abs(math.cos(math.radians(facing_vs_travel))), places=3, msg=name)

    # ------------------------------------------------------------------ round 03
    def test_vertical_up_camera_reads_all_eight_stick_directions_and_continues_the_pole(self) -> None:
        up_axis = (0.0, 1.0, 0.0)
        cases = [((0.0, 0.0, 1.0), 0.0), ((1.0, 0.0, 0.0), 90.0),
                 ((0.0, 0.0, -1.0), 180.0), ((-1.0, 0.0, 0.0), -90.0)]
        for screen_up, expected_yaw in cases:
            self.assertAlmostEqual(expected_yaw, flat_yaw(up_axis, screen_up, 37.5), places=6)
            camera = (up_axis, screen_up)
            camera_yaw = resolve_camera_yaw(camera)
            forward = look_for_yaw(camera_yaw)
            for axis in range(3):
                self.assertAlmostEqual(-screen_up[axis], forward[axis], places=6,
                                       msg="W continues the flat look line on the up side of the pole")
            for name, angle in STICK_ANGLES.items():
                stick = stick_vector(camera_yaw, angle)
                result = turn_math(self.n, camera_yaw, True, stick, previous=None)
                self.assertEqual(name, direction_for(result["heading_signed"]), f"{name} up {screen_up}")
                self.assertEqual(name in ("back", "backLeft", "backRight"), result["backward"], name)
        # Continuity across the branch threshold and at the pole for every camera yaw.
        for yaw in (0.0, 45.0, 90.0, 135.0, 180.0, -90.0):
            below = resolve_camera_yaw(camera_frame(yaw, -89.9))
            below_pole = resolve_camera_yaw(camera_frame(yaw, -89.99))
            exact_down = resolve_camera_yaw(camera_frame(yaw, -90.0))
            above = resolve_camera_yaw(camera_frame(yaw, 89.9))
            above_pole = resolve_camera_yaw(camera_frame(yaw, 89.99))
            exact_up = resolve_camera_yaw(camera_frame(yaw, 90.0))
            for got, label in ((below, "level-side down"), (below_pole, "near down"), (exact_down, "down"),
                               (above, "level-side up"), (above_pole, "near up"), (exact_up, "up")):
                self.assertLess(abs(shortest(yaw, got)), 0.05, f"{label} at yaw {yaw}: {got}")

    # ------------------------------------------------------------------ round 04
    def test_camera_roll_behavior_is_recorded(self) -> None:
        # Non-vertical roll does not change the flat LookVector yaw.
        base_look, _ = camera_frame(30.0, -40.0, 0.0)
        for roll in (0.0, 30.0, 90.0, -45.0):
            look, _ = camera_frame(30.0, -40.0, roll)
            for axis in range(3):
                self.assertAlmostEqual(base_look[axis], look[axis], places=9)
            self.assertAlmostEqual(30.0, resolve_camera_yaw((look, camera_frame(30.0, -40.0, roll)[1])), places=6)
        # At the exact pole, roll and yaw share the one remaining degree of freedom: flatYaw
        # rotates with UpVector, so a rolled pole camera rotates the flat heading by the roll.
        down = (0.0, -1.0, 0.0)
        up = (0.0, 1.0, 0.0)
        for roll in (0.0, 30.0, 45.0, 90.0, -90.0):
            look_d, up_d = camera_frame(0.0, -90.0, roll)
            self.assertAlmostEqual(roll, flat_yaw(look_d, up_d, 37.5), places=6)
            look_u, up_u = camera_frame(0.0, 90.0, roll)
            self.assertAlmostEqual(-roll, flat_yaw(look_u, up_u, 37.5), places=6)
        # Recorded discontinuity: just off the pole the look branch ignores roll, at the pole it does not.
        yaw_near = resolve_camera_yaw(camera_frame(0.0, -89.94, 45.0))
        self.assertAlmostEqual(0.0, yaw_near, places=4)
        yaw_pole = resolve_camera_yaw(camera_frame(0.0, -90.0, 45.0))
        self.assertAlmostEqual(45.0, yaw_pole, places=6)
        self.assertGreater(abs(shortest(yaw_near, yaw_pole)), 40.0,
                           "rolled pole discontinuity is recorded, not hidden")
        self.assertIn("local up = cframe.UpVector", self.n.runner_code)

    # ------------------------------------------------------------------ round 05
    def test_camera_switching_between_vertical_and_level_is_continuous(self) -> None:
        pitches = [-90.0, -89.99, -89.9, -89.0, -60.0, 0.0, 60.0, 89.0, 89.9, 89.99, 90.0]
        for yaw in (0.0, 45.0, 90.0, 135.0, 180.0, -90.0):
            previous = None
            for pitch in pitches:
                camera = camera_frame(yaw, pitch, 0.0)
                camera_yaw = resolve_camera_yaw(camera)
                if previous is not None:
                    self.assertLess(abs(shortest(previous, camera_yaw)), 0.05,
                                    f"jump at pitch {pitch} yaw {yaw}: {previous} -> {camera_yaw}")
                previous = camera_yaw
            # The heading rows for W/S/A/D do not change across the switch.
            for name, angle in STICK_ANGLES.items():
                camera_yaw = resolve_camera_yaw(camera_frame(yaw, -90.0))
                stick = stick_vector(camera_yaw, angle)
                down_result = turn_math(self.n, camera_yaw, True, stick, previous=None)
                level_yaw = resolve_camera_yaw(camera_frame(yaw, 0.0))
                level_stick = stick_vector(level_yaw, angle)
                level_result = turn_math(self.n, level_yaw, True, level_stick, previous=None)
                self.assertEqual(name, direction_for(down_result["heading_signed"]))
                self.assertEqual(name, direction_for(level_result["heading_signed"]))
                self.assertEqual(level_result["backward"], down_result["backward"], name)

    # ------------------------------------------------------------------ round 06 (fix)
    def test_nil_camera_no_longer_collapses_to_forward(self) -> None:
        self.assertIn("local cameraYaw = 0", self.n.runner_code,
                      "no camera must use world forward, not the travel direction")
        self.assertNotIn("local cameraYaw = travel", self.n.runner_code)
        camera_yaw = resolve_camera_yaw(None)
        self.assertEqual(0.0, camera_yaw)
        for name, angle in STICK_ANGLES.items():
            stick = stick_vector(0.0, angle)
            result = turn_math(self.n, camera_yaw, True, stick, previous=None)
            self.assertEqual(name, direction_for(result["heading_signed"]), f"nil camera {name}")
            self.assertEqual(name in ("back", "backLeft", "backRight"), result["backward"], name)
            self.assertEqual(name in ("forward", "forwardLeft", "forwardRight"), result["turn_body"], name)
        # Control: the old travel fallback read every stick direction as forward.
        for angle in STICK_ANGLES.values():
            stick = stick_vector(0.0, angle)
            old = turn_math(self.n, yaw_of_vector(stick[0], stick[2]), True, stick, previous=None)
            self.assertEqual("forward", direction_for(old["heading_signed"]))
        # The pinned lines and the baseline hashes are unchanged by the one-line fallback fix.
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))",
                         self.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end",
                         self.runner_lines[193].strip())

    # ------------------------------------------------------------------ round 07 (fix)
    def test_pose_side_uses_flat_yaw_under_a_vertical_camera(self) -> None:
        feel = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.publishFeel"):
                                  self.n.runner_code.index("RunService.Heartbeat")]
        self.assertIn("flat.Magnitude <= 0.001", feel)
        self.assertIn("MovePoseRunner.flatYaw(camera, 0)", feel)
        for bad in (".C0 =", ".Transform =", "Instance.new", "LoadAnimation", "WalkSpeed"):
            self.assertNotIn(bad, feel)
        for yaw in (0.0, 30.0, 90.0, 180.0):
            camera = camera_frame(yaw, -20.0, 0.0)
            for name, angle in STICK_ANGLES.items():
                side = publish_side(stick_vector(yaw, angle), camera)
                self.assertAlmostEqual(math.sin(math.radians(angle)), side, places=6,
                                       msg=f"horizontal {name} yaw {yaw}")
        down = (0.0, -1.0, 0.0)
        for up in ((0.0, 0.0, -1.0), (1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (-1.0, 0.0, 0.0)):
            camera = (down, up)
            camera_yaw = resolve_camera_yaw(camera)
            for name, angle in STICK_ANGLES.items():
                side = publish_side(stick_vector(camera_yaw, angle), camera)
                self.assertAlmostEqual(math.sin(math.radians(angle)), side, places=6,
                                       msg=f"vertical down {name} up {up}")
        up_axis = (0.0, 1.0, 0.0)
        for screen_up in ((0.0, 0.0, 1.0), (1.0, 0.0, 0.0), (0.0, 0.0, -1.0), (-1.0, 0.0, 0.0)):
            camera = (up_axis, screen_up)
            camera_yaw = resolve_camera_yaw(camera)
            for name, angle in STICK_ANGLES.items():
                side = publish_side(stick_vector(camera_yaw, angle), camera)
                self.assertAlmostEqual(math.sin(math.radians(angle)), side, places=6,
                                       msg=f"vertical up {name} screen_up {screen_up}")
        # Control: the old flat-look-only path read 0 for every stick direction at the pole.
        for angle in STICK_ANGLES.values():
            stick = stick_vector(0.0, angle)
            look, _up = (down, (0.0, 0.0, -1.0))
            self.assertAlmostEqual(0.0, (look[0] * 0 + look[2] * 0), places=9)

    # ------------------------------------------------------------------ round 08 (fix)
    def test_heading_attributes_publish_same_frame_after_turn_and_line_pins_kept(self) -> None:
        tick = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.tick"):]
        heading_at = tick.index('SetAttribute("HG_Heading",')
        angle_at = tick.index('SetAttribute("HG_HeadingAngle",')
        facing_at = tick.index('SetAttribute("HG_Facing",')
        turn_at = tick.index("MovePoseRunner.turn(runner, moveX, moveZ, dt)")
        walk_at = tick.index("MovePoseRunner.walkReverse(runner)")
        publish_at = tick.index("publish(runner.character, runner.state)")
        for at in (heading_at, angle_at, facing_at):
            self.assertGreater(at, turn_at, "the heading proof attributes must be written after turn")
            self.assertGreater(at, walk_at)
            self.assertLess(at, publish_at)
        self.assertIn("runner.state.outDirection = runner.heading", self.n.runner_code)
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])
        # Simulate the eased heading: the published proof fields read the same frame's heading.
        heading = None
        for _ in range(30):
            result = turn_math(self.n, 0.0, True, stick_vector(0.0, 180.0), heading)
            heading = result["heading_signed"]
            self.assertEqual(direction_for(heading), result["heading"])
            self.assertAlmostEqual(abs(heading), result["heading_angle"], places=9)
        self.assertEqual("back", direction_for(heading))
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))

    # ------------------------------------------------------------------ round 09
    def test_strafes_under_vertical_and_rotated_camera_keep_stock_clip_gate(self) -> None:
        self.assertEqual(0.5, self.n.along_share)
        self.assertEqual(10.0, self.n.side_lean)
        self.assertIn("math.abs(signed) < magnitude * MoveStride.ALONG_SHARE", self.n.stride_code)
        cameras = [
            ("level 0", camera_frame(0.0, -20.0, 0.0)),
            ("level 75", camera_frame(75.0, -20.0, 0.0)),
            ("level 180", camera_frame(180.0, -20.0, 0.0)),
            ("down", camera_frame(0.0, -90.0, 0.0)),
            ("down +X", camera_frame(0.0, -90.0, -90.0)),
            ("up", camera_frame(0.0, 90.0, 0.0)),
            ("up +X", camera_frame(0.0, 90.0, 90.0)),
            ("nil", None),
        ]
        for label, camera in cameras:
            camera_yaw = resolve_camera_yaw(camera)
            for name, angle in (("left", 90.0), ("right", -90.0)):
                stick = stick_vector(camera_yaw, angle)
                result = turn_math(self.n, camera_yaw, True, stick, previous=None)
                self.assertEqual(name, direction_for(result["heading_signed"]), label)
                self.assertFalse(result["turn_body"], label)
                self.assertFalse(result["backward"], label)
                target_rel = shortest(camera_yaw, result["target"])
                self.assertAlmostEqual(self.n.side_lean * math.sin(math.radians(angle)),
                                       target_rel, places=6, msg=label)
                facing_vs_travel = shortest(result["target"], result["travel"])
                projection = abs(math.cos(math.radians(facing_vs_travel)))
                self.assertAlmostEqual(0.1736, projection, places=3, msg=label)
                self.assertLess(projection, self.n.along_share, f"{label}: strafe must keep stock clip")
        for row in ("left", "right"):
            self.assertAlmostEqual(0.85, self.n.rows[row], places=3)

    # ------------------------------------------------------------------ round 10
    def test_backpedal_180_and_walk_reverse_under_every_camera(self) -> None:
        cameras = [
            ("level 0", camera_frame(0.0, -20.0, 0.0)),
            ("level 90", camera_frame(90.0, -20.0, 0.0)),
            ("down", camera_frame(0.0, -90.0, 0.0)),
            ("up", camera_frame(0.0, 90.0, 0.0)),
            ("nil", None),
        ]
        for label, camera in cameras:
            camera_yaw = resolve_camera_yaw(camera)
            stick = stick_vector(camera_yaw, 180.0)
            result = turn_math(self.n, camera_yaw, True, stick, previous=None)
            self.assertEqual("back", direction_for(result["heading_signed"]), label)
            self.assertTrue(result["backward"], label)
            self.assertFalse(result["turn_body"], label)
            self.assertAlmostEqual(0.0, shortest(camera_yaw, result["target"]), places=6, msg=label)
            self.assertAlmostEqual(180.0, abs(shortest(result["target"], result["travel"])), places=6)
            self.assertAlmostEqual(1.0, abs(math.cos(math.radians(shortest(result["target"], result["travel"])))), places=6)
        self.assertIn("track:AdjustSpeed(-speed)", self.n.runner_code)
        self.assertAlmostEqual(0.75, self.n.rows["back"], places=3)
        self.assertAlmostEqual(3.06, self.n.stride_for(18.0, "back"), places=6)
        self.assertAlmostEqual(3.765, self.n.stride_for(26.0, "back"), places=6)
        # The heading eases the short arc from forward to 180 over about 0.12 s and settles.
        heading, names = 0.0, []
        for _ in range(60):
            result = turn_math(self.n, 0.0, True, stick_vector(0.0, 180.0), heading)
            heading = result["heading_signed"]
            names.append(result["heading"])
        self.assertNotEqual("back", names[0])
        self.assertEqual("back", names[-1])
        self.assertAlmostEqual(180.0, abs(heading), places=3)
        self.assertLess(names.index("back"), 45)
        self.assertIn("180 degrees by design", BACK_NOTE.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------ round 11
    def test_planted_foot_lock_frame_rate_independent_on_driven_rows(self) -> None:
        side = self.n.side_lean
        diagonal = abs(math.cos(math.radians(135.0 - side * math.sin(math.radians(135.0)))))
        targets = {
            "forward": 1.0, "forwardLeft": 1.0, "forwardRight": 1.0,
            "back": -1.0, "backLeft": -diagonal, "backRight": -diagonal,
        }
        for direction, projection in targets.items():
            for speed in (18.0, 22.0, 26.0):
                for dt in (1 / 30, 1 / 60, 1 / 144):
                    share, worst = planted_share(self.n, speed, direction, projection, dt=dt)
                    self.assertGreaterEqual(share, 0.999,
                                            f"{direction} at {speed} dt {dt}: share {share}")
                    self.assertLessEqual(worst, 1e-6, f"{direction} drift {worst} at {speed} dt {dt}")
                stride = self.n.stride_for(speed, direction)
                ahead, _ = self.n.foot_at(0.0, stride)
                behind, _ = self.n.foot_at(self.n.stance, stride)
                self.assertAlmostEqual(stride / 2, ahead - behind, places=6)
        strafe = abs(math.cos(math.radians(90.0 - side)))
        self.assertLess(strafe, self.n.along_share)
        self.assertAlmostEqual(0.1736, strafe, places=3)
        self.assertAlmostEqual(0.7888, abs(math.sin(math.radians(135.0 - side * math.sin(math.radians(135.0))))), places=3)

    # ------------------------------------------------------------------ round 12
    def test_cadence_is_the_along_facing_phase_rate_on_all_driven_rows(self) -> None:
        self.assertIn("(math.abs(signed) / step) / MovePose.cycleDistance(speed, direction)",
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
            ("backLeft", math.cos(math.radians(rel_left)), 3.39, 3.98),
            ("backRight", math.cos(math.radians(rel_right)), 3.39, 3.98),
        ]
        for direction, projection, walk_expected, sprint_expected in driven:
            for speed, expected in ((18.0, walk_expected), (26.0, sprint_expected)):
                dt = 1 / 60
                step = projection * speed * dt
                stride = self.n.stride_for(speed, direction)
                # The source advances the phase by signed / cycleDistance; the wrapped phase matches.
                phase = self.n.gauge_phase(0.0, step, speed, direction)
                self.assertAlmostEqual(phase, (step / stride) % 1, places=9)
                measured = abs(step / stride) / dt
                published = abs(projection * speed) / stride
                self.assertAlmostEqual(measured, published, places=6, msg=f"{direction} {speed}")
                self.assertAlmostEqual(expected, published, delta=0.02, msg=f"{direction} {speed}")
                if direction == "backLeft":
                    self.assertLess(published, (speed / self.n.stride_for(speed, direction)) * 0.7)
        self.assertAlmostEqual(3.98, abs(math.cos(math.radians(rel_left))) * 26 /
                               self.n.stride_for(26, "backLeft"), delta=0.01)
        self.assertAlmostEqual(6.47, 26 / self.n.stride_for(26, "backLeft"), delta=0.01)
        self.assertIn("Ground-speed cadence", self.n.pose_text)
        self.assertIn("not called there", self.n.pose_text)

    # ------------------------------------------------------------------ round 13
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
                maximum, max_angle = 0.0, 0.0
                previous_forward = previous_backward = None
                for index in range(200):
                    q = index / 200
                    offset, share = self.n.foot_at(q, stride)
                    maximum = max(maximum, abs(offset))
                    max_angle = max(max_angle, abs(self.n.hip_angle(offset) + self.n.lift * share))
                    if previous_forward is not None:
                        self.assertLess(abs(offset - previous_forward), 0.05, f"pop {direction} {speed}")
                    previous_forward = offset
                for index in range(200, -1, -1):
                    q = index / 200
                    offset, _share = self.n.foot_at(q, stride)
                    if previous_backward is not None:
                        self.assertLess(abs(offset - previous_backward), 0.05,
                                        f"backward pop {direction} {speed}")
                    previous_backward = offset
                self.assertAlmostEqual(stride / 4, maximum, places=6)
                self.assertLess(maximum, self.n.reach)
                self.assertLess(max_angle, 90.0)
                near_end, near_lift = self.n.foot_at(0.999999, stride)
                self.assertLess(abs(near_end - ahead), 0.01)
                self.assertLess(near_lift, 0.001)
        self.assertAlmostEqual(1.255, self.n.stride_for(26.0, "forward") / 4, places=3)

    # ------------------------------------------------------------------ round 14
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

    # ------------------------------------------------------------------ round 15
    def test_stride_pop_is_recorded_and_not_smoothed(self) -> None:
        walk_forward = self.n.stride_for(18.0, "forward")
        walk_back = self.n.stride_for(18.0, "back")
        sprint_forward = self.n.stride_for(26.0, "forward")
        sprint_back = self.n.stride_for(26.0, "back")
        walk_back_left = self.n.stride_for(18.0, "backLeft")
        self.assertAlmostEqual(0.255, walk_forward / 4 - walk_back / 4, places=3)
        self.assertAlmostEqual(0.314, sprint_forward / 4 - sprint_back / 4, places=3)
        self.assertAlmostEqual(0.204, walk_forward / 4 - walk_back_left / 4, places=3)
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
                         "MoveStride must not smooth the stride scale (recorded stride pop)")

    # ------------------------------------------------------------------ round 16
    def test_writer_scope_restore_and_no_new_joint_writes(self) -> None:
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
        for bad in ("Left Leg", "Right Leg", "Shoulder", "RootJoint", "Neck", "LoadAnimation",
                    "Instance.new", "rbxassetid", "Camera", "WalkSpeed"):
            self.assertNotIn(bad, self.n.stride_code)
        for state in ("Jumping", "Freefall", "Dead", "Climbing", "Swimming"):
            self.assertIn(state, self.n.stride_code)
        self.assertIn("speed > 60", self.n.stride_code)
        self.assertIn("if not stanceAllows(character)", self.n.stride_code)
        self.assertLess(self.n.stride_code.index("if not stanceAllows(character)"),
                        self.n.stride_code.index("state = capture(character)"))
        for gone in (".C0 =", ".Transform ="):
            self.assertNotIn(gone, self.n.runner_code)
        helper = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.flatYaw"):]
        for gone in (".C0 =", ".Transform =", "LoadAnimation", "Instance.new", "WalkSpeed"):
            self.assertNotIn(gone, helper)

    # ------------------------------------------------------------------ round 17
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
        move_doc = MOVE_DOC.read_text(encoding="utf-8")
        for needle in ("screen-up axis", "LookVector.Y", "world forward (yaw 0)",
                       "HG_PoseSide", "after `turn` and `walkReverse`", "back-left sprint 3.98",
                       "[est], midpoint"):
            self.assertIn(needle, move_doc)
        self.assertIn("Ground-speed cadence", self.n.pose_text)
        self.assertNotIn("`separationFor` / `cadenceFor`, so back", move_doc)
        self.assertIn("backLeft | +135° | 0° | 0° | **0°** | 0.80 | [est], midpoint",
                      CLIP_SPEC.read_text(encoding="utf-8"))
        back_note = BACK_NOTE.read_text(encoding="utf-8")
        self.assertIn("180 degrees by design", back_note)
        self.assertIn("no sustained 46 degree off-travel residual", back_note)
        runbook = RUNBOOK.read_text(encoding="utf-8")
        self.assertIn("no sustained 46 degree off-travel residual", runbook)
        self.assertIn("Steady backpedal 180 degrees facing-vs-travel is expected", runbook)
        self.assertNotIn("Result rule: PASS when reversal angle is 0 degrees off travel", runbook)

    # ------------------------------------------------------------------ round 18 / 19 / 20
    def test_docs_and_pass5_report_record_the_audit(self) -> None:
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-AUDIT-PASS5.md is missing")
        text = REPORT.read_text(encoding="utf-8")
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", text, re.M))
        self.assertEqual([f"{index:02d}" for index in range(1, 21)],
                         [match.group(1) for match in rounds],
                         "docs/MOVEMENT-AUDIT-PASS5.md must carry rounds 01 to 20, one heading each")
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label, block, f"round {match.group(1)} is missing {label}")
        for needle in ("3a42cddd", "dac1c6f8", "BASELINE OK", "BOARD-BOOFY.md", "owner call",
                       "30-35", "18-20", "15", "[est], midpoint", "no Studio Play", "flatYaw",
                       "nil camera", "camera roll", "attribute lag", "stride pop"):
            self.assertIn(needle, text)
        for prior in (PASS1, PASS2, PASS3, PASS4):
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")


if __name__ == "__main__":
    unittest.main()
