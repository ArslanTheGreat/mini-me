"""Movement audit pass 10 (repo side, R6, TEST ONLY): guards for the 20-round audit.

Starts from the pass 9 new problems and the first real Studio Play results on
proof 1d98f4fa / tested 97a3d8bf. Pose-runner lane only: yaw eases once when a
valid input.heading row is given, the heading yaw key has one helper site, the
runner defers the five duplicate step row eases, zero-row turn re-eases skip
easePose, and easePose short-circuits equal values. Gait swing, planted share,
separation, sole, slide and stride pop are the Gait Play Proof Fix chat's lane
(c33e6298-43e0-4b66-aace-c74a198c9213) and are recorded, not changed. No Studio
work, no save, no publish: every round is TEST ONLY.
"""

from __future__ import annotations

import json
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
PLAYER_MOVES = SRC / "client" / "PlayerMoves.luau"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS10.md"
PASS9_REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS9.md"
MOVE_DOC = ROOT / "docs" / "MOVE-POSE.md"
CLIP_SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"
LEAN_CONFLICT = ROOT / "docs" / "SPRINT-LEAN-CONFLICT.md"
BACK_NOTE = ROOT / "docs" / "BACK-REVERSAL-NOTE.md"
RUNBOOK = ROOT / "docs" / "MOVEMENT-PLAY-PROOF-R2.md"
FEED = ROOT / "projects" / "hidden-gems" / "progress.json"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"
BOARD = ROOT / "BOARD-BUFFY.md"
README = ROOT / "README.md"
PASS9_TEST = ROOT / "scripts" / "test" / "test_movement_pass9.py"
PASS8_TEST = ROOT / "scripts" / "test" / "test_movement_pass8.py"
PRIORS = [ROOT / "docs" / f"MOVEMENT-AUDIT-PASS{index}.md" for index in range(1, 10)]
ORDER = ["forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight"]
STICK_ANGLES = {"forward": 0.0, "forwardLeft": 45.0, "left": 90.0, "backLeft": 135.0,
                "back": 180.0, "backRight": -135.0, "right": -90.0, "forwardRight": -45.0}
ROW_YAW = {"forward": 0.0, "forwardLeft": 45.0, "left": 90.0, "backLeft": 135.0,
           "back": 180.0, "backRight": -135.0, "right": -90.0, "forwardRight": -45.0}
SYNTH_LEAN = {"forward": 4.0, "forwardLeft": 6.0, "left": 8.0, "backLeft": 5.0,
              "back": 1.0, "backRight": 5.0, "right": 8.0, "forwardRight": 6.0}
ZERO_ANGLES = {name: 0.0 for name in ORDER}
TURN_GUARD = re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def shortest(start: float, target: float) -> float:
    return (target - start + 180) % 360 - 180


def direction_for(angle: float) -> str:
    index = math.floor(angle / 45 + 0.5) % 8
    return ORDER[index]


def yaw_of_vector(x: float, z: float) -> float:
    return math.degrees(math.atan2(-x, -z))


def flat_yaw(look: tuple[float, float, float], up: tuple[float, float, float], fallback: float) -> float:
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


def camera_frame(yaw: float, pitch: float, roll: float = 0.0):
    def xf(v):
        return rot_y(math.radians(yaw), rot_x(math.radians(pitch), rot_z(math.radians(roll), v)))
    return xf((0.0, 0.0, -1.0)), xf((0.0, 1.0, 0.0))


def resolve_camera_yaw(camera, fallback: float = 0.0) -> float:
    if not camera:
        return fallback
    look, up = camera
    if abs(look[0]) + abs(look[2]) > 0.001:
        return yaw_of_vector(look[0], look[2])
    return flat_yaw(look, up, fallback)


def publish_side(move: tuple[float, float, float], camera) -> float:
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
            fx, fz = 0.0, -1.0
        side = (x / length) * fz + (z / length) * (-fx)
    return side


ALL_CAMERAS = [
    ("nil", None),
    ("level 0", camera_frame(0.0, -20.0, 0.0)),
    ("level 45", camera_frame(45.0, -20.0, 0.0)),
    ("level 90", camera_frame(90.0, -20.0, 0.0)),
    ("level 135", camera_frame(135.0, -20.0, 0.0)),
    ("level 180", camera_frame(180.0, -20.0, 0.0)),
    ("level -90", camera_frame(-90.0, -20.0, 0.0)),
    ("down", camera_frame(0.0, -90.0, 0.0)),
    ("up", camera_frame(0.0, 90.0, 0.0)),
    ("rolled down 45", camera_frame(0.0, -90.0, 45.0)),
    ("rolled up 45", camera_frame(0.0, 90.0, 45.0)),
]


class Numbers:
    def __init__(self) -> None:
        self.pose_text = POSE.read_text(encoding="utf-8")
        self.pose_code = code(self.pose_text)
        self.pose_lines = self.pose_code.splitlines()
        self.runner_text = RUNNER.read_text(encoding="utf-8")
        self.runner_code = code(self.runner_text)
        self.runner_lines = self.runner_text.splitlines()
        self.stride_text = STRIDE.read_text(encoding="utf-8")
        self.stride_code = code(self.stride_text)
        self.moves_text = PLAYER_MOVES.read_text(encoding="utf-8")
        self.moves_code = code(self.moves_text)
        self.walk = self.scalar("WALK_SPEED")
        self.sprint = self.scalar("SPRINT_SPEED")
        self.stride_walk = self.table_value("STRIDE", "walk")
        self.stride_sprint = self.table_value("STRIDE", "sprint")
        self.reach = self.table_value("GAIT", "reach")
        self.stance = self.table_value("GAIT", "stance")
        self.lift = self.table_value("GAIT", "lift")
        rows = re.findall(
            r"^\s*(\w+)\s*=\s*\{\s*yaw\s*=\s*(-?\d+),\s*lean\s*=\s*(-?\d+),\s*bank\s*=\s*(-?\d+),"
            r"\s*waist\s*=\s*(-?\d+),\s*armOpen\s*=\s*(-?\d+),\s*stride\s*=\s*([\d.]+)\s*\}",
            self.pose_code, re.MULTILINE)
        self.rows = {name: float(stride) for name, _yaw, _l, _b, _w, _a, stride in rows}
        self.row_yaws = {name: float(yaw) for name, yaw, *_rest in rows}
        self.row_angles = {
            name: {"lean": float(lean), "bank": float(bank), "waist": float(waist), "armOpen": float(arm_open)}
            for name, _yaw, lean, bank, waist, arm_open, _stride in rows
        }
        self.fallback = re.search(r'MovePose\.DIRECTION_STRIDE_FALLBACK = "(\w+)"', self.pose_code).group(1)
        self.side_lean = float(re.search(r"local SIDE_LEAN = ([\d.]+)", self.runner_code).group(1))
        self.turn_rate = float(re.search(r"local TURN_RATE = ([\d.]+)", self.runner_code).group(1))
        self.quiet = float(re.search(r"MoveStride\.QUIET_SPEED = ([\d.]+)", self.stride_code).group(1))
        self.along_share = float(re.search(r"MoveStride\.ALONG_SHARE = ([\d.]+)", self.stride_code).group(1))
        self.heading_ease = float(re.search(r"MovePose\.alpha\(dt, ([\d.]+)\)", self.runner_code).group(1))
        pose = re.search(r"pose = \{ enter = ([\d.]+), leave = ([\d.]+) \}", self.pose_code)
        self.pose_enter, self.pose_leave = float(pose.group(1)), float(pose.group(2))
        ease_block = re.search(r"MovePose\.EASE = \{(.*?)\n\}", self.pose_code, re.DOTALL).group(1)
        self.ease_turn = float(re.search(r"\bturn\s*=\s*([\d.]+)", ease_block).group(1))
        lean = re.search(r"MovePose\.LEAN = \{\s*walk = (\d+),\s*sprint = (\d+)\s*\}", self.pose_code)
        self.lean_walk, self.lean_sprint = int(lean.group(1)), int(lean.group(2))
        self.sprint_gear = float(re.search(r"MovePose\.SPRINT_GEAR = ([\d.]+)", self.pose_code).group(1))
        fov = re.search(r"MovePose\.FOV = \{\s*base = (\d+),\s*sprint = (\d+),\s*seconds = ([\d.]+)", self.pose_code)
        self.fov = (float(fov.group(1)), float(fov.group(2)), float(fov.group(3)))
        self.backward_dot = float(re.search(r"local BACKWARD_DOT = (-?[\d.]+)", self.moves_code).group(1))
        self.burst_speed_expr = re.search(r"local BURST_SPEED = ([^\n]+)", self.moves_code).group(1).strip()
        self.burst_hold = float(re.search(r"local BURST_HOLD = ([\d.]+)", self.moves_code).group(1))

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
        if current == target:
            return current
        seconds = self.pose_enter if abs(target) >= abs(current) else self.pose_leave
        alpha = 1 - 0.1 ** (dt / seconds)
        return current + (target - current) * alpha

    def ease_yaw(self, current: float, target: float, dt: float) -> float:
        alpha = 1 - 0.1 ** (dt / self.ease_turn)
        return (current + shortest(current, target) * alpha + 180) % 360 - 180

    def gait_phase(self, phase: float, distance: float, speed: float, direction: str | None = None) -> float:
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


def turn_math(numbers: Numbers, camera_yaw: float, moving: bool,
              move: tuple[float, float, float], previous: float | None, dt: float = 1 / 60):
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


def world_heading(move: tuple[float, float, float]):
    if move[0] * move[0] + move[2] * move[2] <= 0.0001:
        return None
    return direction_for(yaw_of_vector(move[0], move[2]))


def step_model(numbers: Numbers, state: dict, move: tuple[float, float, float], heading,
               dt: float = 1 / 60, defer_rows: bool = False, angle_table=None):
    """Pass 10 MovePose.step model: valid heading skips the world yaw ease and defers rows."""
    valid = isinstance(heading, str) and heading in numbers.rows
    world = world_heading(move)
    if world and not valid:
        state["direction"] = world
        state["yaw"] = numbers.ease_yaw(state.get("yaw", 0.0), numbers.row_yaws[world], dt)
    if valid:
        state["direction"] = heading
        state["yaw"] = numbers.ease_yaw(state.get("yaw", 0.0), numbers.row_yaws[heading], dt)
    table = angle_table or ZERO_ANGLES
    for key in ("lean", "bank", "waist", "armOpen"):
        state.setdefault(key, 0.0)
    state.setdefault("stride", 1.0)
    selected = state.get("direction", "forward")
    if not defer_rows:
        for key in ("lean", "bank", "waist", "armOpen"):
            state[key] = numbers.ease_pose(state[key], table.get(selected, 0.0), dt)
        state["stride"] = numbers.ease_pose(state["stride"], numbers.rows.get(selected, 1.0), dt)
    return state


def old_double_yaw_step(numbers: Numbers, state: dict, move: tuple[float, float, float],
                        heading, dt: float = 1 / 60):
    """Pass 9 control: world ease runs even when a valid heading row is passed."""
    world = world_heading(move)
    if world:
        state["direction"] = world
        state["yaw"] = numbers.ease_yaw(state.get("yaw", 0.0), numbers.row_yaws[world], dt)
    if isinstance(heading, str) and heading in numbers.rows:
        state["direction"] = heading
        state["yaw"] = numbers.ease_yaw(state.get("yaw", 0.0), numbers.row_yaws[heading], dt)
    return state


def stride_tick(numbers: Numbers, state: dict, move: tuple[float, float, float],
                camera_yaw: float, moving: bool, previous: float | None, dt: float = 1 / 60):
    """Runner tick after pass 10: step defers stride and turn eases it from the captured value."""
    prev = state["stride"]
    step_model(numbers, state, move, state.get("heading"), dt, defer_rows=True)
    result = turn_math(numbers, camera_yaw, moving, move, previous, dt)
    row = numbers.rows.get(result["heading"], numbers.rows["forward"])
    state["stride"] = numbers.ease_pose(prev, row, dt)
    state["direction"] = result["heading"]
    state["heading"] = result["heading"]
    state["heading_signed"] = result["heading_signed"]
    return state["stride"], result


def angle_tick(numbers: Numbers, state: dict, move: tuple[float, float, float],
               camera_yaw: float, angle_table: dict[str, float], dt: float = 1 / 60):
    """Runner tick after pass 10: step defers rows; turn re-eases only nonzero rows."""
    prev = {key: state.get(key, 0.0) for key in ("lean", "bank", "waist", "armOpen")}
    prev_stride = state.get("stride", 1.0)
    step_model(numbers, state, move, state.get("heading"), dt, defer_rows=True, angle_table=angle_table)
    result = turn_math(numbers, camera_yaw, True, move, state.get("heading_signed"), dt)
    for key in ("lean", "bank", "waist", "armOpen"):
        target = angle_table.get(result["heading"], 0.0)
        if target != 0 or prev[key] != 0:
            state[key] = numbers.ease_pose(prev[key], target, dt)
        else:
            state[key] = 0
    state["stride"] = numbers.ease_pose(prev_stride, numbers.rows[result["heading"]], dt)
    state["direction"] = result["heading"]
    state["heading"] = result["heading"]
    state["heading_signed"] = result["heading_signed"]
    return result


class MovementPass10Test(unittest.TestCase):
    def setUp(self) -> None:
        self.n = Numbers()
        self.runner_lines = self.n.runner_lines

    def turn_section(self) -> str:
        turn = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.turn"):]
        return turn[:turn.index("function MovePoseRunner.walkReverse")]

    def tick_section(self) -> str:
        return self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.tick"):]

    def baseline_ok(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))

    # ------------------------------------------------------------------ round 01
    def test_round01_tree_baseline_and_prior_records_intact(self) -> None:
        self.baseline_ok()
        for prior in PRIORS:
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")
        for prior in PRIORS[1:]:
            self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", prior.read_text(encoding="utf-8"), re.M)),
                             f"{prior.name} must keep its 20 rounds")
        self.assertEqual(18.0, self.n.walk)
        self.assertEqual(26.0, self.n.sprint)
        self.assertAlmostEqual(4.08, self.n.stride_walk, places=3)
        self.assertAlmostEqual(5.02, self.n.stride_sprint, places=3)
        self.assertAlmostEqual(2.0, self.n.reach, places=3)
        self.assertAlmostEqual(0.5, self.n.stance, places=3)
        self.assertAlmostEqual(55.0, self.n.lift, places=3)
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))",
                         self.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end",
                         self.runner_lines[193].strip())
        self.assertTrue(self.runner_lines[514].lstrip().startswith("--"))
        self.assertTrue(self.runner_lines[515].lstrip().startswith("--"))
        self.assertTrue(self.runner_lines[516].lstrip().startswith("--"))
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])
        self.assertEqual(735, len(self.runner_lines))
        guarded = [index for index, line in enumerate(self.n.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)

    # ------------------------------------------------------------------ round 02
    def test_round02_pass9_angle_rows_and_yaw_ease_hold(self) -> None:
        tick = self.tick_section()
        capture = ("runner.clip = clipState; runner.prevLean = runner.state.lean; "
                   "runner.prevBank = runner.state.bank; runner.prevWaist = runner.state.waist; "
                   "runner.prevArmOpen = runner.state.armOpen")
        self.assertIn(capture, tick)
        self.assertLess(tick.index(capture), tick.index("runner.prevStride = runner.state.stride; MovePose.step(runner.state"))
        self.assertIn("heading = runner.heading, deferRows = true,", tick)
        self.assertIn("runner.state.direction = runner.heading;", self.turn_section())
        # Synthetic nonzero row control: still targets the current heading row (forward 4), not world left 8.
        move = stick_vector(90.0, 0.0)
        dt = 1 / 60
        state = {"stride": 1.0, "lean": 0.0, "bank": 0.0, "waist": 0.0, "armOpen": 0.0,
                 "heading": None, "heading_signed": None, "direction": None}
        angle_tick(self.n, state, move, 90.0, SYNTH_LEAN, dt)
        self.assertEqual("forward", state["direction"])
        self.assertAlmostEqual(self.n.ease_pose(0.0, SYNTH_LEAN["forward"], dt), state["lean"], places=9)
        self.assertNotAlmostEqual(self.n.ease_pose(0.0, SYNTH_LEAN["left"], dt), state["lean"], places=3)
        for label, camera in ALL_CAMERAS:
            camera_yaw = resolve_camera_yaw(camera)
            for name, angle in STICK_ANGLES.items():
                move = stick_vector(camera_yaw, angle)
                state = {"stride": 1.0, "lean": 0.0, "bank": 0.0, "waist": 0.0, "armOpen": 0.0,
                         "heading": None, "heading_signed": None, "direction": None}
                for _ in range(240):
                    result = angle_tick(self.n, state, move, camera_yaw, SYNTH_LEAN)
                self.assertEqual(name, state["direction"], f"{label} {name}")
                self.assertAlmostEqual(self.n.rows[name], state["stride"], places=4, msg=f"{label} {name}")
                self.assertAlmostEqual(0.0, shortest(ROW_YAW[name], result["heading_signed"]), places=3,
                                       msg=f"{label} {name}")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 03 (fix: double yaw ease)
    def test_round03_heading_yaw_eases_once_not_twice(self) -> None:
        pose = self.n.pose_code
        self.assertIn('if name and not (type(input.heading) == "string" and MovePose.ANGLES[input.heading]) then', pose)
        self.assertIn("state.yaw = MovePose.easeHeadingYaw(state.yaw, targetYaw, dt)", pose)
        self.assertNotIn("state.yaw = state.yaw + MovePose.shortest(state.yaw, targetYaw)", pose)
        guarded = [index for index, line in enumerate(self.n.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        dt = 1 / 60
        move = stick_vector(90.0, 0.0)  # camera yaw 90 + W: world left 90, heading row forward 0
        new_state = {"yaw": 0.0, "direction": None}
        old_state = {"yaw": 0.0, "direction": None}
        step_model(self.n, new_state, move, "forward", dt)
        old_double_yaw_step(self.n, old_state, move, "forward", dt)
        self.assertAlmostEqual(0.0, new_state["yaw"], places=9,
                               msg="valid heading row forward must ease once toward 0, not via world 90")
        self.assertGreater(abs(old_state["yaw"]), 6.0,
                           "old control eases toward world 90 then back, leaving a wrong transient")
        self.assertNotAlmostEqual(new_state["yaw"], old_state["yaw"], places=3)
        # Short way diagonal and back from -90 with camera yaw 90 and 0.
        for camera_yaw in (0.0, 90.0, 135.0, -90.0):
            for name, angle in STICK_ANGLES.items():
                move = stick_vector(camera_yaw, angle)
                state = {"yaw": -90.0 if name == "back" else 0.0, "direction": None}
                target = ROW_YAW[name]
                step_model(self.n, state, move, name, dt)
                self.assertAlmostEqual(self.n.ease_yaw(-90.0 if name == "back" else 0.0, target, dt),
                                       state["yaw"], places=9, msg=f"{camera_yaw} {name}")
                for _ in range(240):
                    step_model(self.n, state, move, name, dt)
                self.assertAlmostEqual(0.0, shortest(target, state["yaw"]), places=3,
                                       msg=f"{camera_yaw} {name}")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 04 (fix: one heading yaw key site)
    def test_round04_single_heading_yaw_ease_key_site(self) -> None:
        pose = self.n.pose_code
        self.assertEqual(1, pose.count('MovePose.EASE["turn"]'),
                         "the heading yaw ease string key must have one single site")
        helper = pose[pose.index("function MovePose.easeHeadingYaw"):pose.index("MovePose.STEP_LIFT")]
        self.assertIn('return (yaw + MovePose.shortest(yaw, targetYaw) * MovePose.alpha(dt, MovePose.EASE["turn"]) + 180) % 360 - 180',
                      helper)
        for line in helper.splitlines():
            self.assertNotRegex(line, TURN_GUARD, f"guarded token in helper: {line}")
        self.assertAlmostEqual(0.18, self.n.ease_turn, places=6)
        self.assertIn("state.yaw = MovePose.easeHeadingYaw(state.yaw, targetYaw, dt)", pose)
        # 90% at 0.18 s and short way across the 180 degree seam.
        yaw = 0.0
        for _ in range(11):
            yaw = self.n.ease_yaw(yaw, 90.0, 1 / 60)
        self.assertGreater(yaw, 0.0)
        self.assertLess(yaw, 90.0)
        self.assertAlmostEqual(20.0, shortest(170.0, -170.0), places=6)
        wrapped = self.n.ease_yaw(170.0, -170.0, 1 / 60)
        self.assertLess(abs(shortest(-170.0, wrapped)), abs(shortest(-170.0, 170.0)))
        self.baseline_ok()

    # ------------------------------------------------------------------ round 05 (fix: deferred step row eases)
    def test_round05_step_defers_five_row_eases_for_runner(self) -> None:
        pose = self.n.pose_code
        block = pose[pose.index("if not input.deferRows then"):]
        block = block[:block.index("end", block.index("state.stride = MovePose.easePose")) + 3]
        for needle in ("state.lean = MovePose.easePose(state.lean, angles.lean, dt)",
                       "state.bank = MovePose.easePose(state.bank, angles.bank, dt)",
                       "state.waist = MovePose.easePose(state.waist, angles.waist, dt)",
                       "state.armOpen = MovePose.easePose(state.armOpen, angles.armOpen, dt)",
                       "state.stride = MovePose.easePose(state.stride, angles.stride, dt)"):
            self.assertIn(needle, block)
        tick = self.tick_section()
        self.assertIn("runner.prevStride = runner.state.stride; MovePose.step(runner.state", tick)
        self.assertIn("deferRows = true", tick)
        self.assertEqual(735, len(self.runner_lines))
        dt = 1 / 60
        move = stick_vector(0.0, 90.0)
        # Runner path: step defers, so rows stay untouched until turn sets them from the captured values.
        deferred = {"yaw": 0.0, "direction": None, "lean": 0.0, "bank": 0.0, "waist": 0.0,
                    "armOpen": 0.0, "stride": 1.0, "heading": "left", "heading_signed": 90.0}
        step_model(self.n, deferred, move, deferred["heading"], dt, defer_rows=True,
                   angle_table=SYNTH_LEAN)
        self.assertEqual(0.0, deferred["lean"])
        self.assertAlmostEqual(1.0, deferred["stride"], places=9)
        # Direct caller without deferRows still eases once toward the selected row.
        direct = {"yaw": 0.0, "direction": None, "lean": 0.0, "bank": 0.0, "waist": 0.0,
                  "armOpen": 0.0, "stride": 1.0}
        step_model(self.n, direct, move, None, dt, defer_rows=False, angle_table=SYNTH_LEAN)
        self.assertEqual("left", direct["direction"])
        self.assertAlmostEqual(self.n.ease_pose(0.0, SYNTH_LEAN["left"], dt), direct["lean"], places=9)
        self.assertAlmostEqual(self.n.ease_pose(1.0, self.n.rows["left"], dt), direct["stride"], places=9)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 06 (fix: zero-row ease calls)
    def test_round06_turn_skips_zero_row_ease_calls(self) -> None:
        turn = self.turn_section()
        for key in ("lean", "bank", "waist", "armOpen"):
            self.assertIn(
                f"runner.state.{key} = if strideRow.{key} ~= 0 or (runner.prev{key[0].upper() + key[1:]} "
                f"or runner.state.{key}) ~= 0 then MovePose.easePose(", turn)
        self.assertEqual(735, len(self.runner_lines))
        dt = 1 / 60
        move = stick_vector(0.0, 0.0)
        calls = {"count": 0}

        def tick(prev_value, target, start):
            prev = {"lean": start}
            angle_table = {"forward": target}
            state = {"stride": 1.0, "lean": start, "bank": 0.0, "waist": 0.0, "armOpen": 0.0,
                     "heading": "forward", "heading_signed": 0.0, "direction": "forward"}
            before = state["lean"]
            target_now = angle_table["forward"]
            if target_now != 0 or before != 0:
                calls["count"] += 1
                state["lean"] = self.n.ease_pose(before, target_now, dt)
            else:
                state["lean"] = 0
            return state["lean"]
        self.assertEqual(0.0, tick(0.0, 0.0, 0.0))
        self.assertEqual(0, calls["count"], "zero-to-zero rows must not call easePose")
        calls["count"] = 0
        value = tick(0.0, 6.0, 0.0)
        self.assertEqual(1, calls["count"])
        self.assertAlmostEqual(self.n.ease_pose(0.0, 6.0, dt), value, places=9)
        calls["count"] = 0
        value = tick(6.0, 0.0, 6.0)
        self.assertEqual(1, calls["count"], "leaving a nonzero row must still ease")
        self.assertAlmostEqual(6.0 + (0.0 - 6.0) * (1 - 0.1 ** (dt / 0.35)), value, places=9)
        # Synthetic runner tick with all actual zero rows: stays zero on every camera/stick.
        for label, camera in ALL_CAMERAS:
            camera_yaw = resolve_camera_yaw(camera)
            for name, angle in STICK_ANGLES.items():
                move = stick_vector(camera_yaw, angle)
                state = {"stride": 1.0, "lean": 0.0, "bank": 0.0, "waist": 0.0, "armOpen": 0.0,
                         "heading": None, "heading_signed": None, "direction": None}
                for _ in range(60):
                    angle_tick(self.n, state, move, camera_yaw, ZERO_ANGLES)
                for key in ("lean", "bank", "waist", "armOpen"):
                    self.assertEqual(0.0, state[key], f"{label} {name} {key}")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 07 (fix: easePose short-circuit)
    def test_round07_ease_pose_zero_target_short_circuit_and_rates(self) -> None:
        pose = self.n.pose_code
        self.assertIn("if current == target then", pose)
        self.assertIn("return current", pose)
        self.assertAlmostEqual(0.30, self.n.pose_enter, places=6)
        self.assertAlmostEqual(0.35, self.n.pose_leave, places=6)
        dt = 1 / 60
        for value in (0.0, 3.0, -4.0):
            self.assertEqual(value, self.n.ease_pose(value, value, dt))
        enter = self.n.ease_pose(0.0, 6.0, dt)
        self.assertAlmostEqual(6.0 * (1 - 0.1 ** (dt / 0.30)), enter, places=9)
        leave = self.n.ease_pose(6.0, 0.0, dt)
        self.assertAlmostEqual(6.0 * 0.1 ** (dt / 0.35), leave, places=9)
        previous = 0.0
        for _ in range(120):
            now = self.n.ease_pose(previous, 6.0, dt)
            self.assertGreaterEqual(now, previous)
            self.assertLessEqual(now, 6.0)
            previous = now
        self.assertAlmostEqual(6.0, previous, places=3)
        # One ease per frame on the synthetic same-frame row target.
        state = {"stride": 1.0, "lean": 0.0, "bank": 0.0, "waist": 0.0, "armOpen": 0.0,
                 "heading": None, "heading_signed": None, "direction": None}
        move = stick_vector(0.0, 45.0)
        angle_tick(self.n, state, move, 0.0, SYNTH_LEAN, dt)
        self.assertAlmostEqual(self.n.ease_pose(0.0, SYNTH_LEAN["forwardLeft"], dt), state["lean"], places=9)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 08 (direct caller fallback)
    def test_round08_direct_callers_keep_world_fallback_one_ease(self) -> None:
        header = self.n.pose_text[self.n.pose_text.index("-- One frame."):self.n.pose_text.index("function MovePose.step")]
        self.assertIn("heading", header)
        self.assertIn("world-axis directionOf row is the fallback for direct callers", header)
        self.assertEqual(2, len([line for line in header.splitlines()
                                 if line.startswith("--") and ("One frame" in line or "row from the runner" in line)]))
        dt = 1 / 60
        for name, angle in STICK_ANGLES.items():
            move = stick_vector(0.0, angle)
            self.assertEqual(name, world_heading(move))
            state = {"yaw": 0.0, "direction": None}
            step_model(self.n, state, move, None, dt)
            self.assertEqual(name, state["direction"])
            self.assertAlmostEqual(self.n.ease_yaw(0.0, ROW_YAW[name], dt), state["yaw"], places=9)
            if abs(ROW_YAW[name]) > 0.0:
                self.assertLess(abs(shortest(state["yaw"], ROW_YAW[name])), abs(shortest(0.0, ROW_YAW[name])))
        move = stick_vector(90.0, 0.0)  # world left 90
        for bad in (None, "bogus", "", 5):
            state = {"yaw": 0.0, "direction": None}
            step_model(self.n, state, move, bad, dt)
            self.assertEqual("left", state["direction"])
            self.assertAlmostEqual(self.n.ease_yaw(0.0, 90.0, dt), state["yaw"], places=9)
        valid = {"yaw": 0.0, "direction": None}
        step_model(self.n, valid, move, "forward", dt)
        self.assertEqual("forward", valid["direction"])
        self.assertAlmostEqual(0.0, valid["yaw"], places=9)
        report = REPORT.read_text(encoding="utf-8")
        self.assertIn("world-axis fallback", report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 09 (camera rows and yaw)
    def test_round09_pose_direction_and_yaw_camera_poses_same_frame(self) -> None:
        turn = self.turn_section()
        self.assertIn("runner.state.outDirection = runner.heading; runner.state.outYaw = runner.headingSigned;", turn)
        self.assertIn("runner.state.outYaw = runner.headingSigned", turn)
        self.assertIn('SetAttribute("HG_PoseYaw", MovePose.roundProof(state.outYaw, 10))',
                      self.n.runner_code)
        for label, camera in ALL_CAMERAS:
            camera_yaw = resolve_camera_yaw(camera)
            for name, angle in STICK_ANGLES.items():
                move = stick_vector(camera_yaw, angle)
                heading = None
                result = None
                for _ in range(240):
                    result = turn_math(self.n, camera_yaw, True, move, heading)
                    heading = result["heading_signed"]
                self.assertEqual(name, result["heading"], f"{label} {name}")
                if name == "back":
                    self.assertAlmostEqual(180.0, abs(result["heading_signed"]), places=3)
                else:
                    self.assertAlmostEqual(ROW_YAW[name], result["heading_signed"], places=3)
        tick = self.tick_section()
        turn_at = tick.index("MovePoseRunner.turn(runner, moveX, moveZ, dt)")
        for needle in ('SetAttribute("HG_Heading",', 'SetAttribute("HG_HeadingAngle",', 'SetAttribute("HG_Facing",'):
            self.assertGreater(tick.index(needle), turn_at)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("02-vertical-camera", "10-heading-lag", "PASS"):
            self.assertIn(needle, report)
        self.assertIn("shot 02", report.lower())
        self.assertIn("shot 10", report.lower())
        self.baseline_ok()

    # ------------------------------------------------------------------ round 10 (stride rows and Play)
    def test_round10_pose_stride_scaled_rows_and_play_rotated_separations(self) -> None:
        self.assertAlmostEqual(4.08, self.n.stride_walk, places=3)
        self.assertAlmostEqual(5.02, self.n.stride_sprint, places=3)
        self.assertAlmostEqual(2.0, self.n.reach, places=3)
        self.assertAlmostEqual(0.5, self.n.stance, places=3)
        self.assertAlmostEqual(55.0, self.n.lift, places=3)
        for label, camera in ALL_CAMERAS:
            camera_yaw = resolve_camera_yaw(camera)
            for name, angle in STICK_ANGLES.items():
                move = stick_vector(camera_yaw, angle)
                state = {"stride": 1.0, "heading": None, "heading_signed": None, "direction": None}
                result = None
                for _ in range(240):
                    stride, result = stride_tick(self.n, state, move, camera_yaw, True, state["heading_signed"])
                self.assertEqual(name, result["heading"], f"{label} {name}")
                self.assertAlmostEqual(self.n.rows[name], stride, places=4, msg=f"{label} {name}")
        self.assertIn('character:GetAttribute("HG_PoseDirection")', self.n.stride_code)
        self.assertNotIn('character:GetAttribute("HG_PoseStride")', self.n.stride_code)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("4.10", "3.89", "4.17", "3.41", "2.04", "1.53", "1.938", "1.632", "gait", "c33e6298"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 11 (side/heading attributes and Play proof)
    def test_round11_pose_side_heading_facing_and_play_proof_status(self) -> None:
        for label, camera in ALL_CAMERAS:
            for name, angle in (("left", 90.0), ("right", -90.0), ("back", 180.0), ("forward", 0.0)):
                stick = stick_vector(resolve_camera_yaw(camera), angle)
                self.assertAlmostEqual(math.sin(math.radians(angle)), publish_side(stick, camera),
                                       places=6, msg=f"{label} {name}")
        self.assertIn("function MovePoseRunner.flatYaw", self.n.runner_code)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("1d98f4fa", "97a3d8bf", "shot 01", "shot 02", "shot 08", "shot 10",
                       "nameplate", "fresh Play", "local only"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 12 (backpedal and walkReverse)
    def test_round12_backpedal_and_walkreverse_unchanged_play_back_recorded(self) -> None:
        for label, camera in (("level 0", camera_frame(0.0, -20.0, 0.0)),
                              ("level 90", camera_frame(90.0, -20.0, 0.0)),
                              ("down", camera_frame(0.0, -90.0, 0.0)),
                              ("up", camera_frame(0.0, 90.0, 0.0)),
                              ("nil", None)):
            camera_yaw = resolve_camera_yaw(camera)
            stick = stick_vector(camera_yaw, 180.0)
            result = turn_math(self.n, camera_yaw, True, stick, previous=None)
            self.assertEqual("back", direction_for(result["heading_signed"]), label)
            self.assertTrue(result["backward"], label)
            self.assertFalse(result["turn_body"], label)
            self.assertAlmostEqual(0.0, shortest(camera_yaw, result["target"]), places=6, msg=label)
            self.assertAlmostEqual(180.0, abs(result["heading_signed"]), places=3, msg=label)
        self.assertIn("track:AdjustSpeed(-speed)", self.n.runner_code)
        self.assertAlmostEqual(0.75, self.n.rows["back"], places=3)
        self.assertAlmostEqual(3.06, self.n.stride_for(18.0, "back"), places=6)
        self.assertAlmostEqual(3.765, self.n.stride_for(26.0, "back"), places=6)
        self.assertEqual(0.12, self.n.heading_ease)
        self.assertIn("180 degrees by design", BACK_NOTE.read_text(encoding="utf-8"))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("4.18", "1.53", "back", "c33e6298", "gait"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 13 (back diagonal and sprint gate)
    def test_round13_back_diagonal_est_and_shift_sprint_gate_recorded(self) -> None:
        self.assertAlmostEqual(0.80, self.n.rows["backLeft"], places=3)
        self.assertAlmostEqual(0.80, self.n.rows["backRight"], places=3)
        self.assertAlmostEqual(3.264, self.n.stride_for(18.0, "backLeft"), places=4)
        self.assertAlmostEqual(4.016, self.n.stride_for(26.0, "backLeft"), places=4)
        self.assertAlmostEqual(1.632, self.n.stride_for(18.0, "backLeft") / 2, places=4)
        self.assertAlmostEqual(2.008, self.n.stride_for(26.0, "backLeft") / 2, places=4)
        self.assertIn("backLeft | +135° | 0° | 0° | **0°** | 0.80 | [est], midpoint",
                      CLIP_SPEC.read_text(encoding="utf-8"))
        # No-backward-sprint gate: S+A and S+D dot the flat camera forward at -0.7071, below BACKWARD_DOT -0.2.
        self.assertAlmostEqual(-0.2, self.n.backward_dot, places=6)
        self.assertAlmostEqual(-0.7071, math.cos(math.radians(135.0)), places=3)
        self.assertLess(math.cos(math.radians(135.0)), self.n.backward_dot,
                        "Shift+S+A/S+D is denied by the existing no-backward-sprint gate")
        self.assertGreater(math.cos(math.radians(0.0)), self.n.backward_dot)
        self.assertLess(math.cos(math.radians(180.0)), self.n.backward_dot)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("3.41", "1.632", "Shift+S+A", "Shift+S+D", "did not sprint", "BACKWARD_DOT",
                       "runbook", "owner"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 14 (first real Play gait failures)
    def test_round14_first_real_play_gait_failures_recorded_overlap(self) -> None:
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("0.057", "0.196", "4.16", "4.18", "2.04", "2.51", "2.48", "1.03",
                       "3.06", "1.167", "0.069", "0.02", "29", "1.29", "0.255", "4.1",
                       "c33e6298", "gait", "overlap", "not changed"):
            self.assertIn(needle, report)
        # Gait values are unchanged here: the Gait Play Proof Fix chat owns them.
        self.assertAlmostEqual(4.08, self.n.stride_walk, places=3)
        self.assertAlmostEqual(5.02, self.n.stride_sprint, places=3)
        self.assertAlmostEqual(2.0, self.n.reach, places=3)
        self.assertAlmostEqual(0.5, self.n.stance, places=3)
        self.assertAlmostEqual(55.0, self.n.lift, places=3)
        # Start overshoot 29 is the old PlayerMoves burst expression; Play proof R2 merged it
        # away, so the burst now starts at SPRINT_SPEED.
        self.assertEqual("SPRINT_SPEED", self.n.burst_speed_expr)
        self.assertNotIn("SPRINT_SPEED + 3", self.n.burst_speed_expr)
        self.assertAlmostEqual(26.0 + 3.0, 29.0)
        self.assertAlmostEqual(0.20, self.n.burst_hold, places=3)
        self.assertIn("start overshoot 29", report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 15 (proof attributes Play status)
    def test_round15_proof_attributes_published_and_play_owed(self) -> None:
        for name in ("HG_PoseDirection", "HG_PoseYaw", "HG_PoseLean", "HG_PoseBank", "HG_PoseWaist",
                     "HG_PoseArmOpen", "HG_PoseStride", "HG_PoseSpeed", "HG_PoseTrueSpeed",
                     "HG_PoseSprint", "HG_PoseFov"):
            self.assertIn(f'SetAttribute("{name}"', self.n.runner_code)
        for name in ("HG_PoseTurnBank", "HG_StepLift", "HG_PoseLift", "HG_PoseSide"):
            self.assertIn(f'SetAttribute("{name}"', self.n.runner_code)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("shot 01", "shot 02", "shot 08", "shot 10", "PASS", "03-walk-gait",
                       "04-sprint-gait", "05-rotated-camera", "06-back", "07-back-diagonal",
                       "09-stride-pop", "fresh Play", "current main"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 16 (pins scope lean)
    def test_round16_runner_pins_scope_attributes_order_sprint_lean(self) -> None:
        self.assertEqual(735, len(self.runner_lines))
        turn = self.turn_section()
        for gone in (".C0 =", ".Transform ="):
            self.assertNotIn(gone, self.n.runner_code)
        for bad in ("Instance.new", "LoadAnimation", "WalkSpeed", "FieldOfView"):
            self.assertNotIn(bad, turn)
        self.assertNotIn("Camera", self.n.pose_code)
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
        self.assertEqual((3, 8), (self.n.lean_walk, self.n.lean_sprint))
        conflict = LEAN_CONFLICT.read_text(encoding="utf-8")
        for needle in ("30-35", "18-20", "12 ±4", "Recommendation"):
            self.assertIn(needle, conflict)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("owner call", "30-35", "18-20", "15", "sprint lean"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 17 (baseline verify)
    def test_round17_locked_baseline_verify_and_guarded_tokens(self) -> None:
        self.baseline_ok()
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        files = baseline.sources()
        recorded = baseline.pinned(note)
        for item in ("turn", "walkReverse", "turnAlign.RigidityEnabled", "walk clip id"):
            self.assertEqual(recorded[item], baseline.fingerprint(files, item), f"baseline item {item}")
        guarded = [index for index, line in enumerate(self.n.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        self.assertEqual(18.0, self.n.walk)
        self.assertEqual(26.0, self.n.sprint)
        report = REPORT.read_text(encoding="utf-8")
        self.assertIn("BASELINE OK", report)

    # ------------------------------------------------------------------ round 18 (stale prior checks updated)
    def test_round18_stale_prior_assertions_updated_and_pass9_checks_hold(self) -> None:
        pass9 = PASS9_TEST.read_text(encoding="utf-8")
        pass8 = PASS8_TEST.read_text(encoding="utf-8")
        self.assertIn("MovePose.easeHeadingYaw", pass9)
        self.assertIn("runner.state.lean = if strideRow.lean", pass9)
        self.assertIn("MovePose.easeHeadingYaw", pass8)
        self.assertIn("MovePose.shortest(yaw, targetYaw)", pass8)
        self.assertEqual(20, len(re.findall(r"^    def test_", pass9, re.M)))
        self.assertEqual(20, len(re.findall(r"^    def test_", pass8, re.M)))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("test_movement_pass9.py", "test_movement_pass8.py", "stale", "20"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 19 (docs/feed/queue/board)
    def test_round19_report_feed_queue_board_movedoc_count_mirror(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import post_heading
        self.assertEqual([], post_heading.check("BUCK", "claim holds; movement audit pass 10", ["a line"], True))
        self.assertTrue(any("claim" in bad for bad in
                            post_heading.check("BUCK", "movement audit pass 10", ["a line"], True)))
        board = BOARD.read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; movement audit pass 10", board.lower())
        move_doc = MOVE_DOC.read_text(encoding="utf-8")
        for needle in ("deferRows", "easeHeadingYaw", "zero-row", "pass 10", "world-axis fallback",
                       "fresh Play", "test_movement_pass10.py"):
            self.assertIn(needle, move_doc)
        feed = json.loads(FEED.read_text(encoding="utf-8"))
        titles = [row.get("title", "") for row in feed.get("features", [])]
        self.assertTrue(any("Movement audit pass 10" in title for title in titles),
                        "progress.json is missing the pass 10 feature entry")
        notes = feed.get("not_proven", [])
        pass10_note = next((row for row in notes if "Movement audit pass 10" in row), None)
        self.assertIsNotNone(pass10_note, "progress.json is missing the pass 10 not-proven line")
        for needle in ("TEST ONLY", "no Studio Play", "easeHeadingYaw", "deferRows", "gait",
                       "c33e6298", "fresh Play", "owner call", "0.057", "BACKWARD_DOT"):
            self.assertIn(needle, pass10_note)
        queue = QUEUE.read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 10", queue)
        readme = README.read_text(encoding="utf-8")
        self.assertRegex(readme, r"# \d+ tests, stdlib only; this gate also runs the suite")
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("count mirror", "maintain.py", "full suite", "post_heading.py", "BOARD-BUFFY.md"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 20 (close-out)
    def test_round20_close_out_20_rounds_and_open_debt(self) -> None:
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-AUDIT-PASS10.md is missing")
        text = REPORT.read_text(encoding="utf-8")
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", text, re.M))
        self.assertEqual([f"{index:02d}" for index in range(1, 21)],
                         [match.group(1) for match in rounds],
                         "docs/MOVEMENT-AUDIT-PASS10.md must carry rounds 01 to 20, one heading each")
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label, block, f"round {match.group(1)} is missing {label}")
        for needle in ("1d98f4fa", "97a3d8bf", "BASELINE OK", "BOARD-BUFFY.md", "owner call",
                       "30-35", "18-20", "15", "[est], midpoint", "no Studio Play", "flatYaw",
                       "exact pole", "HG_PoseStride", "HG_PoseYaw", "0.7888", "0.70", "2.04",
                       "2.51", "1.03", "8 s", "±180", "HG_Facing", "full suite", "known pre-existing",
                       "735", "world-axis fallback", "easeHeadingYaw", "deferRows", "BACKWARD_DOT",
                       "0.057", "0.196", "4.16", "4.18", "3.06", "0.069", "1.29", "3.41",
                       "4.10", "3.89", "4.17", "1.53", "1.632", "c33e6298", "fresh Play",
                       "count mirror", "not changed", "string key", "CPU"):
            self.assertIn(needle, text)
        # Prior reports intact and not overwritten.
        for prior in PRIORS:
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")
        for prior in PRIORS[1:]:
            self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", prior.read_text(encoding="utf-8"), re.M)),
                             f"{prior.name} must keep its 20 rounds")
        pass9 = PASS9_REPORT.read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 9", pass9)
        self.assertNotIn("MOVEMENT-AUDIT-PASS10", pass9)


if __name__ == "__main__":
    unittest.main()
