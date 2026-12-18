"""Movement audit pass 6 (repo side, R6, TEST ONLY): guards for the 20-round audit.

Audits the pass 5 fixes and the two pass 5 records: camera roll at the exact pole,
HG_PoseStride under a rotated camera, the nil-camera fallback, vertical up/down cameras
with every stick direction, camera switching, strafes, backpedal 180, planted-foot lock,
cadence, foot sweep, swing sole, attribute order and lag and stride pop. Two small code
fixes landed: HG_PoseStride now eases from the camera-relative heading row instead of the
world-axis direction, and HG_PoseSide with no camera reads world forward instead of 0.
Locked baseline hashes and pinned line numbers stay unchanged. No Studio and no Play
claim: every round is TEST ONLY.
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
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS6.md"
PASS1 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS1.md"
PASS2 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS2.md"
PASS3 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS3.md"
PASS4 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS4.md"
PASS5 = ROOT / "docs" / "MOVEMENT-AUDIT-PASS5.md"
MOVE_DOC = ROOT / "docs" / "MOVE-POSE.md"
CLIP_SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"
LEAN_CONFLICT = ROOT / "docs" / "SPRINT-LEAN-CONFLICT.md"
RUNBOOK = ROOT / "docs" / "MOVEMENT-PLAY-PROOF.md"
BACK_NOTE = ROOT / "docs" / "BACK-REVERSAL-NOTE.md"
FEED = ROOT / "projects" / "hidden-gems" / "progress.json"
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
    """MovePoseRunner.publishFeel side after pass 6, re-applied."""
    x, z = move[0], move[2]
    length = math.hypot(x, z)
    side = 0.0
    if length > 0.0001:
        if camera:
            look, up = camera
            flat_x, flat_z = look[0], look[2]
            magnitude = math.hypot(flat_x, flat_z)
            if magnitude <= 0.001:
                yaw = math.radians(flat_yaw(look, up, 0.0))
                flat_x, flat_z = -math.sin(yaw), -math.cos(yaw)
                magnitude = 1.0
            fx, fz = flat_x / magnitude, flat_z / magnitude
        else:
            # pass 6: no camera reads world forward (yaw 0), the same flat heading as turn
            fx, fz = 0.0, -1.0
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
        pose = re.search(r"pose = \{ enter = ([\d.]+), leave = ([\d.]+) \}", self.pose_code)
        self.pose_enter, self.pose_leave = float(pose.group(1)), float(pose.group(2))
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

    def ease_pose(self, current: float, target: float, dt: float) -> float:
        seconds = self.pose_enter if abs(target) >= abs(current) else self.pose_leave
        alpha = 1 - 0.1 ** (dt / seconds)
        return current + (target - current) * alpha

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


def stride_after_step(numbers: Numbers, state: dict, move: tuple[float, float, float],
                      camera_yaw: float, moving: bool, previous: float | None, dt: float = 1 / 60):
    """One tick's stride path after pass 6: capture prevStride, MovePose.step world row, then turn
    re-eases the stride from prevStride toward the camera-relative heading row."""
    world_name = direction_for(yaw_of_vector(move[0], move[2])) if moving else "forward"
    state["stride"] = numbers.ease_pose(state["stride"], numbers.rows[world_name], dt)
    prev = state["prev"]
    # MovePoseRunner.turn: heading from the same math, then stride from runner.heading row.
    result = turn_math(numbers, camera_yaw, moving, move, previous, dt)
    row = numbers.rows.get(result["heading"], numbers.rows["forward"])
    state["prev"] = prev
    state["stride"] = numbers.ease_pose(prev, row, dt)
    return state["stride"], result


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


class MovementPass6Test(unittest.TestCase):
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
        for prior in (PASS1, PASS2, PASS3, PASS4, PASS5):
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")
        for prior in (PASS2, PASS3, PASS4):
            self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", prior.read_text(encoding="utf-8"), re.M)),
                             f"{prior.name} must keep its 20 rounds")
        self.assertEqual(18.0, self.n.walk)
        self.assertEqual(26.0, self.n.sprint)
        self.assertAlmostEqual(4.08, self.n.stride_walk, places=3)
        self.assertAlmostEqual(5.02, self.n.stride_sprint, places=3)
        self.assertAlmostEqual(2.0, self.n.reach, places=3)
        self.assertAlmostEqual(0.5, self.n.stance, places=3)
        self.assertAlmostEqual(55.0, self.n.lift, places=3)
        # Every pinned line anchor from passes 4 and 5 is still where it was.
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))",
                         self.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end",
                         self.runner_lines[193].strip())
        self.assertTrue(self.runner_lines[514].lstrip().startswith("--"))
        self.assertTrue(self.runner_lines[515].lstrip().startswith("--"))
        self.assertTrue(self.runner_lines[516].lstrip().startswith("--"))
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])

    # ------------------------------------------------------------------ round 02 (pass 5 fix audit)
    def test_nil_camera_world_forward_and_pass5_line_kept(self) -> None:
        self.assertIn("local cameraYaw = 0", self.n.runner_code,
                      "no camera must use world forward, not the travel direction")
        self.assertNotIn("local cameraYaw = travel", self.n.runner_code)
        self.assertEqual(0.0, resolve_camera_yaw(None))
        for name, angle in STICK_ANGLES.items():
            stick = stick_vector(0.0, angle)
            result = turn_math(self.n, 0.0, True, stick, previous=None)
            self.assertEqual(name, direction_for(result["heading_signed"]), f"nil camera {name}")
            self.assertEqual(name in ("back", "backLeft", "backRight"), result["backward"], name)
            self.assertEqual(name in ("forward", "forwardLeft", "forwardRight"), result["turn_body"], name)
        # Control: the old travel fallback read every stick direction as forward.
        for angle in STICK_ANGLES.values():
            stick = stick_vector(0.0, angle)
            old = turn_math(self.n, yaw_of_vector(stick[0], stick[2]), True, stick, previous=None)
            self.assertEqual("forward", direction_for(old["heading_signed"]))
        self.assertEqual("\tlocal cameraYaw = 0 -- pass 5: no camera reads world forward, not travel",
                         self.runner_lines[188])

    # ------------------------------------------------------------------ round 03
    def test_vertical_down_camera_reads_all_eight_stick_directions(self) -> None:
        self.assertIn("local up = cframe.UpVector", self.n.runner_code)
        self.assertIn("look.Y > 0", self.n.runner_code)
        down = (0.0, -1.0, 0.0)
        for up in ((0.0, 0.0, -1.0), (1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (-1.0, 0.0, 0.0)):
            self.assertAlmostEqual(flat_yaw(down, up, 37.5), flat_yaw(down, up, -91.0), places=9)
            self.assertEqual(37.5, flat_yaw(down, (0.0, 1.0, 0.0), 37.5))
            camera_yaw = resolve_camera_yaw((down, up))
            forward = look_for_yaw(camera_yaw)
            for axis in range(3):
                self.assertAlmostEqual(up[axis], forward[axis], places=6)
            for name, angle in STICK_ANGLES.items():
                stick = stick_vector(camera_yaw, angle)
                result = turn_math(self.n, camera_yaw, True, stick, previous=None)
                self.assertEqual(name, direction_for(result["heading_signed"]), f"{name} up {up}")
                self.assertEqual(name in ("forward", "forwardLeft", "forwardRight"), result["turn_body"], name)
                self.assertEqual(name in ("back", "backLeft", "backRight"), result["backward"], name)

    # ------------------------------------------------------------------ round 04
    def test_vertical_up_camera_and_pole_continuity_zero_roll(self) -> None:
        up_axis = (0.0, 1.0, 0.0)
        cases = [((0.0, 0.0, 1.0), 0.0), ((1.0, 0.0, 0.0), 90.0),
                 ((0.0, 0.0, -1.0), 180.0), ((-1.0, 0.0, 0.0), -90.0)]
        for screen_up, expected_yaw in cases:
            self.assertAlmostEqual(expected_yaw, flat_yaw(up_axis, screen_up, 37.5), places=6)
            camera_yaw = resolve_camera_yaw((up_axis, screen_up))
            forward = look_for_yaw(camera_yaw)
            for axis in range(3):
                self.assertAlmostEqual(-screen_up[axis], forward[axis], places=6)
            for name, angle in STICK_ANGLES.items():
                stick = stick_vector(camera_yaw, angle)
                result = turn_math(self.n, camera_yaw, True, stick, previous=None)
                self.assertEqual(name, direction_for(result["heading_signed"]), f"{name} up {screen_up}")
                self.assertEqual(name in ("back", "backLeft", "backRight"), result["backward"], name)
        for yaw in (0.0, 45.0, 90.0, 135.0, 180.0, -90.0):
            previous = None
            for pitch in (-89.9, -89.99, -90.0, 89.9, 89.99, 90.0):
                got = resolve_camera_yaw(camera_frame(yaw, pitch))
                self.assertLess(abs(shortest(yaw, got)), 0.05, f"yaw {yaw} pitch {pitch}")
                previous = got
            self.assertIsNotNone(previous)

    # ------------------------------------------------------------------ round 05 (recorded only)
    def test_camera_roll_at_exact_pole_is_recorded_not_changed(self) -> None:
        # Non-vertical roll does not change the flat LookVector yaw.
        base_look, _ = camera_frame(30.0, -40.0, 0.0)
        for roll in (0.0, 30.0, 90.0, -45.0):
            look, up = camera_frame(30.0, -40.0, roll)
            for axis in range(3):
                self.assertAlmostEqual(base_look[axis], look[axis], places=9)
            self.assertAlmostEqual(30.0, resolve_camera_yaw((look, up)), places=6)
        # At the exact pole roll and yaw are one degree of freedom; flatYaw rotates with roll.
        down, up_axis = (0.0, -1.0, 0.0), (0.0, 1.0, 0.0)
        for roll in (0.0, 30.0, 45.0, 90.0, -90.0):
            look_d, up_d = camera_frame(0.0, -90.0, roll)
            self.assertAlmostEqual(roll, flat_yaw(look_d, up_d, 37.5), places=6)
            look_u, up_u = camera_frame(0.0, 90.0, roll)
            self.assertAlmostEqual(-roll, flat_yaw(look_u, up_u, 37.5), places=6)
        # Recorded discontinuity just off the pole against the exact pole.
        yaw_near = resolve_camera_yaw(camera_frame(0.0, -89.94, 45.0))
        self.assertAlmostEqual(0.0, yaw_near, places=4)
        yaw_pole = resolve_camera_yaw(camera_frame(0.0, -90.0, 45.0))
        self.assertAlmostEqual(45.0, yaw_pole, places=6)
        self.assertGreater(abs(shortest(yaw_near, yaw_pole)), 40.0)
        # No roll hack was added: the camera still has no roll source in the movement code.
        for bad in ("RightVector", "roll", "Roll"):
            self.assertNotIn(bad, self.n.runner_code, f"unexpected roll code: {bad}")
        report = REPORT.read_text(encoding="utf-8") if REPORT.is_file() else ""
        self.assertIn("exact pole", report)

    # ------------------------------------------------------------------ round 06 (fix)
    def test_pose_stride_follows_the_camera_relative_heading_row(self) -> None:
        tick = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.tick"):]
        self.assertIn("runner.prevStride = runner.state.stride; MovePose.step(runner.state", tick)
        self.assertLess(tick.index("runner.prevStride = runner.state.stride"), tick.index("MovePose.step("))
        turn = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.turn"):]
        turn = turn[:turn.index("function MovePoseRunner.walkReverse")]
        self.assertIn("local strideRow = MovePose.ANGLES[runner.heading] or MovePose.ANGLES.forward", turn)
        self.assertIn("runner.state.stride = MovePose.easePose(runner.prevStride or runner.state.stride, strideRow.stride, dt)", turn)
        self.assertIn("runner.state.outStride = runner.state.stride", turn)
        # The camera-relative row agrees with HG_PoseDirection under a rotated camera.
        for camera_yaw in (0.0, 90.0, 180.0, -90.0):
            for name, angle in STICK_ANGLES.items():
                move = stick_vector(camera_yaw, angle)
                state = {"stride": 1.0, "prev": 1.0}
                heading = None
                out_stride = 1.0
                for _ in range(240):
                    state["prev"] = state["stride"]
                    out_stride, result = stride_after_step(self.n, state, move, camera_yaw, True, heading)
                    heading = result["heading_signed"]
                    self.assertEqual(name, result["heading"], f"camera {camera_yaw} {name}")
                self.assertAlmostEqual(self.n.rows[name], out_stride, places=4,
                                       msg=f"camera {camera_yaw} {name}")
                self.assertAlmostEqual(self.n.rows[name], state["stride"], places=4)
        # Control: the old world-axis target mismatched HG_PoseDirection under a 90 degree camera.
        move = stick_vector(90.0, 0.0)
        world_name = direction_for(yaw_of_vector(move[0], move[2]))
        self.assertEqual("left", world_name)
        self.assertAlmostEqual(0.85, self.n.rows[world_name], places=3)
        self.assertAlmostEqual(1.00, self.n.rows["forward"], places=3)

    # ------------------------------------------------------------------ round 07 (fix)
    def test_pose_side_reads_world_forward_with_no_camera(self) -> None:
        feel = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.publishFeel"):]
        feel = feel[:feel.index("RunService.Heartbeat")]
        self.assertIn("flat = Vector3.new(0, 0, -1)", feel)
        self.assertNotIn("if camera and len > 0.0001", feel)
        self.assertIn("flat.Magnitude <= 0.001", feel)
        self.assertIn("MovePoseRunner.flatYaw(camera, 0)", feel)
        for bad in (".C0 =", ".Transform =", "Instance.new", "LoadAnimation", "WalkSpeed"):
            self.assertNotIn(bad, feel)
        for name, angle in STICK_ANGLES.items():
            stage = stick_vector(0.0, angle)
            side = publish_side(stage, None)
            self.assertAlmostEqual(math.sin(math.radians(angle)), side, places=6, msg=f"nil camera {name}")
        # Level and vertical cameras keep the pass 5 behavior.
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

    # ------------------------------------------------------------------ round 08
    def test_camera_switching_between_vertical_level_and_new_camera(self) -> None:
        pitches = [-90.0, -89.99, -89.9, -89.0, -60.0, 0.0, 60.0, 89.0, 89.9, 89.99, 90.0]
        for yaw in (0.0, 45.0, 90.0, 135.0, 180.0, -90.0):
            previous = None
            for pitch in pitches:
                camera_yaw = resolve_camera_yaw(camera_frame(yaw, pitch, 0.0))
                if previous is not None:
                    self.assertLess(abs(shortest(previous, camera_yaw)), 0.05,
                                    f"jump at pitch {pitch} yaw {yaw}: {previous} -> {camera_yaw}")
                previous = camera_yaw
            for name, angle in STICK_ANGLES.items():
                down_yaw = resolve_camera_yaw(camera_frame(yaw, -90.0))
                down = turn_math(self.n, down_yaw, True, stick_vector(down_yaw, angle), previous=None)
                level_yaw = resolve_camera_yaw(camera_frame(yaw, 0.0))
                level = turn_math(self.n, level_yaw, True, stick_vector(level_yaw, angle), previous=None)
                self.assertEqual(name, direction_for(down["heading_signed"]))
                self.assertEqual(name, direction_for(level["heading_signed"]))
                self.assertEqual(level["backward"], down["backward"], name)
        # An instant camera swap with a new yaw goes through the 0.12 s heading ease, not a snap.
        heading = 0.0
        result = turn_math(self.n, 90.0, True, stick_vector(90.0, 0.0), heading)
        self.assertEqual("forward", result["heading"])
        self.assertLess(abs(result["heading_signed"]), 90.0, "a camera swap must not snap the heading")
        heading = result["heading_signed"]
        for _ in range(60):
            result = turn_math(self.n, 90.0, True, stick_vector(90.0, 0.0), heading)
            heading = result["heading_signed"]
        self.assertAlmostEqual(0.0, heading, places=3)
        turn = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.turn"):]
        self.assertIn("local camera = workspace.CurrentCamera", turn[:turn.index("function MovePoseRunner.walkReverse")])

    # ------------------------------------------------------------------ round 09
    def test_strafes_keep_stock_clip_and_pose_stride_row_under_every_camera(self) -> None:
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
                side = publish_side(stick, camera)
                self.assertAlmostEqual(math.sin(math.radians(angle)), side, places=6, msg=f"{label} {name}")
                self.assertAlmostEqual(0.85, self.n.rows[name], places=3)
        self.assertNotIn("MovePose.ease", self.n.stride_code)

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
            side = publish_side(stick, camera)
            self.assertAlmostEqual(0.0, side, places=6, msg=f"back side {label}")
        self.assertIn("track:AdjustSpeed(-speed)", self.n.runner_code)
        self.assertAlmostEqual(0.75, self.n.rows["back"], places=3)
        self.assertAlmostEqual(3.06, self.n.stride_for(18.0, "back"), places=6)
        self.assertAlmostEqual(3.765, self.n.stride_for(26.0, "back"), places=6)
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
                dt = 1 / 60
                step = projection * speed * dt
                stride = self.n.stride_for(speed, direction)
                phase = self.n.gauge_phase(0.0, step, speed, direction)
                self.assertAlmostEqual(phase, (step / stride) % 1, places=9)
                measured = abs(step / stride) / dt
                published = abs(projection * speed) / stride
                self.assertAlmostEqual(measured, published, places=6, msg=f"{direction} {speed}")
                self.assertAlmostEqual(expected, published, delta=0.02, msg=f"{direction} {speed}")
                if direction == "backLeft":
                    self.assertAlmostEqual(speed / stride, published, places=6)
        self.assertAlmostEqual(5.51, 18 / self.n.stride_for(18, "backLeft"), delta=0.01)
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
    def test_heading_and_stride_attributes_publish_same_frame_after_turn(self) -> None:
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
        turn = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.turn"):]
        turn = turn[:turn.index("function MovePoseRunner.walkReverse")]
        self.assertLess(turn.index("runner.state.outDirection = runner.heading"),
                        turn.index("runner.state.outStride = runner.state.stride"))
        self.assertLess(turn.index("runner.state.outStride = runner.state.stride"),
                        turn.index("return angle"))
        self.assertIn('SetAttribute("HG_PoseStride", MovePose.roundProof(state.outStride, 100))',
                      self.n.runner_code)
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])
        # The eased heading field and published row agree over 30 frames of a reversal.
        heading = None
        for _ in range(30):
            result = turn_math(self.n, 0.0, True, stick_vector(0.0, 180.0), heading)
            heading = result["heading_signed"]
            self.assertEqual(direction_for(heading), result["heading"])
            self.assertAlmostEqual(abs(heading), result["heading_angle"], places=9)
        self.assertEqual("back", direction_for(heading))

    # ------------------------------------------------------------------ round 16 (recorded only)
    def test_stride_pop_is_recorded_and_stride_attribute_does_not_change_gait(self) -> None:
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
        # MoveStride reads HG_StrideDirection (camera-relative), not HG_PoseStride.
        self.assertIn('character:GetAttribute("HG_PoseDirection")', self.n.stride_code)
        self.assertNotIn('character:GetAttribute("HG_PoseStride")', self.n.stride_code)
        self.assertIn('SetAttribute("HG_StrideDirection", direction)', self.n.stride_code)

    # ------------------------------------------------------------------ round 17
    def test_writer_scope_restore_and_no_new_joint_writes_after_pass6(self) -> None:
        priorities = {}
        for path in sorted(SRC.rglob("*.luau")):
            found = re.findall(r"RenderPriority\.Character\.Value\s*\+\s*(\d+)", path.read_text(encoding="utf-8"))
            if found:
                priorities[path.name] = max(int(value) for value in found)
        self.assertEqual(12, priorities.get("MoveStride.luau"))
        self.assertEqual(13, priorities.get("PickaxeCarry.luau"))
        for name, value in priorities.items():
            if name not in ("MoveStride.luau", "PickaxeCarry.luau"):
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
        for gone in (".C0 =", ".Transform ="):
            self.assertNotIn(gone, self.n.runner_code)
        helper = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.flatYaw"):]
        for gone in (".C0 =", ".Transform =", "LoadAnimation", "Instance.new", "WalkSpeed"):
            self.assertNotIn(gone, helper)
        # The pass 6 edits add no joint, instance, animation, camera write or WalkSpeed write.
        turn = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.turn"):]
        turn = turn[:turn.index("function MovePoseRunner.walkReverse")]
        for bad in ("Instance.new", "LoadAnimation", "WalkSpeed", "FieldOfView"):
            self.assertNotIn(bad, turn)
        feel = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.publishFeel"):]
        feel = feel[:feel.index("RunService.Heartbeat")]
        for bad in ("Instance.new", "LoadAnimation", "WalkSpeed", "FieldOfView", ".CFrame ="):
            self.assertNotIn(bad, feel)
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))

    # ------------------------------------------------------------------ round 18
    def test_sprint_lean_conflict_and_pass6_docs_feed_stay_recorded(self) -> None:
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
                       "HG_PoseSide", "after `turn` and `walkReverse`", "back-left sprint 6.47",
                       "[est], midpoint", "HG_PoseStride"):
            self.assertIn(needle, move_doc)
        self.assertIn("camera-relative heading row", move_doc)
        self.assertIn("with no camera", move_doc)
        self.assertIn("Ground-speed cadence", self.n.pose_text)
        self.assertIn("backLeft | +135° | 0° | 0° | **0°** | 0.80 | [est], midpoint",
                      CLIP_SPEC.read_text(encoding="utf-8"))
        back_note = BACK_NOTE.read_text(encoding="utf-8")
        self.assertIn("180 degrees by design", back_note)
        self.assertIn("no sustained 46 degree off-travel residual", back_note)
        runbook = RUNBOOK.read_text(encoding="utf-8")
        self.assertIn("no sustained 46 degree off-travel residual", runbook)
        # The pass 6 feed entry and its not-proven line exist, with the honest open list.
        import json
        feed = json.loads(FEED.read_text(encoding="utf-8"))
        titles = [row.get("title", "") for row in feed.get("features", [])]
        self.assertTrue(any("Movement audit pass 6" in title for title in titles),
                        "progress.json is missing the pass 6 feature entry")
        notes = feed.get("not_proven", [])
        self.assertTrue(any("Movement audit pass 6" in row for row in notes),
                        "progress.json is missing the pass 6 not-proven line")
        pass6_note = next(row for row in notes if "Movement audit pass 6" in row)
        for needle in ("no Studio Play", "exact pole", "HG_PoseStride", "owner call", "[est], midpoint"):
            self.assertIn(needle, pass6_note)

    # ------------------------------------------------------------------ round 19
    def test_shared_docs_board_heading_rule_and_prior_reports_intact(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import post_heading
        self.assertEqual([], post_heading.check("BUCK", "claim holds; movement audit pass 6", ["a line"], True))
        self.assertTrue(any("claim" in bad for bad in
                            post_heading.check("BUCK", "movement audit pass 6", ["a line"], True)),
                        "the open claim must be named in the board topic")
        board = (ROOT / "BOARD-BUFFY.md").read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        for needle in ("BOARD-BOOFY.md", "SAVE-LOCK.md"):
            self.assertTrue((ROOT / needle).is_file(), f"{needle} is missing")
        self.assertTrue(any(SRC.rglob("RusticShapes.luau")) or
                        any((ROOT / "projects").rglob("RusticShapes.luau")),
                        "RusticShapes.luau is missing")
        # No prior pass report was overwritten and the pass 5 report keeps its pass 5 content.
        pass5 = PASS5.read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 5", pass5)
        self.assertNotIn("Movement audit pass 6", pass5)

    # ------------------------------------------------------------------ round 20
    def test_pass6_report_record_and_close_out(self) -> None:
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-AUDIT-PASS6.md is missing")
        text = REPORT.read_text(encoding="utf-8")
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", text, re.M))
        self.assertEqual([f"{index:02d}" for index in range(1, 21)],
                         [match.group(1) for match in rounds],
                         "docs/MOVEMENT-AUDIT-PASS6.md must carry rounds 01 to 20, one heading each")
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label, block, f"round {match.group(1)} is missing {label}")
        for needle in ("d7ed937c", "BASELINE OK", "BOARD-BOOFY.md", "owner call",
                       "30-35", "18-20", "15", "[est], midpoint", "no Studio Play", "flatYaw",
                       "exact pole", "HG_PoseStride", "camera roll", "attribute lag",
                       "stride pop", "nil camera", "HG_PoseSide", "camera-relative heading row"):
            self.assertIn(needle, text)
        for prior in (PASS1, PASS2, PASS3, PASS4, PASS5):
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")


if __name__ == "__main__":
    unittest.main()
