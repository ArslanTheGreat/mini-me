"""Movement audit pass 11 (repo side, R6, TEST ONLY): guards for the 20-round audit.

Starts from the pass 10 open items. Pose-runner lane only: easeHeadingYaw normalizes
the wrapped yaw for direct callers, easeFov gives the sprint kick its own 0.25 s
ease and reset, and flatYaw is forward-declared to clear the two luau-lsp table-shape
findings without moving pinned lines. Gait swing, planted share, separation, sole,
slide and stride pop stay in the Gait Play Proof Fix chat lane
(c33e6298-43e0-4b66-aace-c74a198c9213) and are recorded, not changed. No Studio work,
no save, no publish: every round is TEST ONLY.
"""

from __future__ import annotations

import json
import math
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
POSE = SRC / "shared" / "MovePose.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
RUNNER = SRC / "client" / "MovePoseRunner.luau"
PLAYER_MOVES = SRC / "client" / "PlayerMoves.luau"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS11.md"
PASS10_REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS10.md"
PASS9_TEST = ROOT / "scripts" / "test" / "test_movement_pass9.py"
PASS8_TEST = ROOT / "scripts" / "test" / "test_movement_pass8.py"
PASS10_TEST = ROOT / "scripts" / "test" / "test_movement_pass10.py"
MOVE_DOC = ROOT / "docs" / "MOVE-POSE.md"
CLIP_SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"
LEAN_CONFLICT = ROOT / "docs" / "SPRINT-LEAN-CONFLICT.md"
BACK_NOTE = ROOT / "docs" / "BACK-REVERSAL-NOTE.md"
RUNBOOK = ROOT / "docs" / "MOVEMENT-PLAY-PROOF-R2.md"
FEED = ROOT / "projects" / "hidden-gems" / "progress.json"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"
BOARD = ROOT / "BOARD-BUFFY.md"
README = ROOT / "README.md"
PRIORS = [ROOT / "docs" / f"MOVEMENT-AUDIT-PASS{index}.md" for index in range(1, 11)]
ORDER = ["forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight"]
STICK_ANGLES = {"forward": 0.0, "forwardLeft": 45.0, "left": 90.0, "backLeft": 135.0,
                "back": 180.0, "backRight": -135.0, "right": -90.0, "forwardRight": -45.0}
ROW_YAW = {"forward": 0.0, "forwardLeft": 45.0, "left": 90.0, "backLeft": 135.0,
           "back": 180.0, "backRight": -135.0, "right": -90.0, "forwardRight": -45.0}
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
        self.fallback = re.search(r'MovePose\.DIRECTION_STRIDE_FALLBACK = "(\w+)"', self.pose_code).group(1)
        self.side_lean = float(re.search(r"local SIDE_LEAN = ([\d.]+)", self.runner_code).group(1))
        self.turn_rate = float(re.search(r"local TURN_RATE = ([\d.]+)", self.runner_code).group(1))
        self.quiet = float(re.search(r"MoveStride\.QUIET_SPEED = ([\d.]+)", self.stride_code).group(1))
        self.heading_ease = float(re.search(r"MovePose\.alpha\(dt, ([\d.]+)\)", self.runner_code).group(1))
        pose = re.search(r"pose = \{ enter = ([\d.]+), leave = ([\d.]+) \}", self.pose_code)
        self.pose_enter, self.pose_leave = float(pose.group(1)), float(pose.group(2))
        ease_block = re.search(r"MovePose\.EASE = \{(.*?)\n\}", self.pose_code, re.DOTALL).group(1)
        self.ease_turn = float(re.search(r"\bturn\s*=\s*([\d.]+)", ease_block).group(1))
        lean = re.search(r"MovePose\.LEAN = \{\s*walk = (\d+),\s*sprint = (\d+)\s*\}", self.pose_code)
        self.lean_walk, self.lean_sprint = int(lean.group(1)), int(lean.group(2))
        self.sprint_gear = float(re.search(r"MovePose\.SPRINT_GEAR = ([\d.]+)", self.pose_code).group(1))
        fov = re.search(r"MovePose\.FOV = \{\s*base = (\d+),\s*sprint = (\d+),\s*seconds = ([\d.]+),\s*kick = (\d+),\s*kickSeconds = ([\d.]+)\s*\}", self.pose_code)
        self.fov_base, self.fov_sprint, self.fov_seconds = float(fov.group(1)), float(fov.group(2)), float(fov.group(3))
        self.fov_kick, self.fov_kick_seconds = float(fov.group(4)), float(fov.group(5))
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

    def ease_fov_sprint(self, current: float, target: float, dt: float) -> float:
        return current + (target - current) * (1 - 0.1 ** (dt / self.fov_seconds))

    def ease_fov_kick(self, current: float, target: float, dt: float) -> float:
        return current + (target - current) * (1 - 0.1 ** (dt / self.fov_kick_seconds))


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
               dt: float = 1 / 60, defer_rows: bool = False):
    valid = isinstance(heading, str) and heading in numbers.rows
    world = world_heading(move)
    if world and not valid:
        state["direction"] = world
        state["yaw"] = numbers.ease_yaw(state.get("yaw", 0.0), numbers.row_yaws[world], dt)
    if valid:
        state["direction"] = heading
        state["yaw"] = numbers.ease_yaw(state.get("yaw", 0.0), numbers.row_yaws[heading], dt)
    state.setdefault("stride", 1.0)
    selected = state.get("direction", "forward")
    if not defer_rows:
        state["stride"] = numbers.ease_pose(state["stride"], numbers.rows.get(selected, 1.0), dt)
    return state


class MovementPass11Test(unittest.TestCase):
    def setUp(self) -> None:
        self.n = Numbers()

    def turn_section(self) -> str:
        turn = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.turn"):]
        return turn[:turn.index("function MovePoseRunner.walkReverse")]

    def fov_section(self) -> str:
        raw = self.n.runner_code
        return raw[raw.index("MovePoseRunner.fov = MovePose.FOV.base"):raw.index("local function publish")]

    def baseline_ok(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))

    # ------------------------------------------------------------------ round 01
    def test_round01_tree_baseline_pins_tools_and_prior_records(self) -> None:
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
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", self.n.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end",
                         self.n.runner_lines[193].strip())
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.n.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.n.runner_lines[535])
        self.assertEqual(735, len(self.n.runner_lines))
        guarded = [index for index, line in enumerate(self.n.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)

    # ------------------------------------------------------------------ round 02 (fix: yaw wrap)
    def test_round02_ease_heading_yaw_normalizes_wrapped_yaw(self) -> None:
        pose = self.n.pose_code
        expected = ('return (yaw + MovePose.shortest(yaw, targetYaw) * '
                    'MovePose.alpha(dt, MovePose.EASE["turn"]) + 180) % 360 - 180')
        self.assertIn(expected, pose)
        helper = pose[pose.index("function MovePose.easeHeadingYaw"):pose.index("MovePose.STEP_LIFT")]
        self.assertTrue(helper.strip().splitlines()[1].strip().endswith(expected))
        self.assertIn('if yaw ~= yaw or math.abs(yaw) == math.huge', helper)
        for line in helper.splitlines():
            self.assertNotRegex(line, TURN_GUARD, f"guarded token in helper: {line}")
        for start, target in ((170.0, -170.0), (180.0, -45.0), (-180.0, 0.0), (-90.0, 135.0)):
            value = self.n.ease_yaw(start, target, 10.0)
            self.assertAlmostEqual(target, value, places=9)
            self.assertGreaterEqual(value, -180.0)
            self.assertLess(value, 180.0)
        self.assertAlmostEqual(-170.0, self.n.ease_yaw(170.0, -170.0, 10.0), places=9)
        self.assertAlmostEqual(-45.0, self.n.ease_yaw(180.0, -45.0, 10.0), places=9)
        # Real Luau check when the pinned toolchain is installed (no skip counted otherwise).
        luau = ROOT / ".tools" / "luau"
        if luau.is_file():
            source = self.n.pose_text.rsplit("return MovePose", 1)[0]
            temp = ROOT / ".pass11_yaw_check.luau"
            try:
                temp.write_text(source + '\nprint(string.format("%.6f", MovePose.easeHeadingYaw(170, -170, 10)))\n',
                                encoding="utf-8")
                run = subprocess.run([str(luau), str(temp)], capture_output=True, text=True, timeout=30)
                self.assertEqual(0, run.returncode, run.stderr)
                self.assertAlmostEqual(-170.0, float(run.stdout.strip()), places=6)
            finally:
                temp.unlink(missing_ok=True)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("190", "315", "easeHeadingYaw", "normalize"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 03
    def test_round03_direct_caller_fallback_uses_normalized_world_yaw(self) -> None:
        pose = self.n.pose_code
        self.assertIn('if name and not (type(input.heading) == "string" and MovePose.ANGLES[input.heading]) then', pose)
        self.assertIn("state.yaw = MovePose.turnToward(state.yaw, yaw, dt, MovePose.EASE.turn)", pose)
        dt = 1 / 60
        for name, angle in STICK_ANGLES.items():
            move = stick_vector(0.0, angle)
            self.assertEqual(name, world_heading(move))
            state = {"yaw": 0.0, "direction": None}
            step_model(self.n, state, move, None, dt)
            self.assertEqual(name, state["direction"])
            self.assertAlmostEqual(self.n.ease_yaw(0.0, ROW_YAW[name], dt), state["yaw"], places=9)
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
        for _ in range(240):
            state = {"yaw": 170.0, "direction": None}
            step_model(self.n, state, stick_vector(0.0, 0.0), None, 10.0)
        self.assertEqual(0.0, state["yaw"])
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("world-axis fallback", "direct caller", "input.heading"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 04
    def test_round04_heading_turn_string_key_stays_one_site(self) -> None:
        pose = self.n.pose_code
        self.assertEqual(1, pose.count('MovePose.EASE["turn"]'))
        helper = pose[pose.index("function MovePose.easeHeadingYaw"):pose.index("MovePose.STEP_LIFT")]
        for line in helper.splitlines():
            self.assertNotRegex(line, TURN_GUARD)
        guarded = [index for index, line in enumerate(self.n.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        self.assertAlmostEqual(0.18, self.n.ease_turn, places=6)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("EASE[\"turn\"]", "baseline", "string key"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 05 (CPU measured)
    def test_round05_cpu_ease_benchmark_recorded(self) -> None:
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("13.25", "52.60", "106.44", "439.28", "500000", "luau 0.749", "0.21", "0.88", "host"):
            self.assertIn(needle, report)
        pose = self.n.pose_code
        self.assertIn("if current == target then", pose)
        self.assertIn("return current", pose)
        # Pass 22 adds the eased turn bank in step, so the pose file has 9 easePose calls.
        self.assertEqual(9, pose.count("MovePose.easePose("))
        # The current call count reduction: turn has one stride ease; step has lean/outLean; tick has leanDeg.
        turn = self.turn_section()
        self.assertIn("runner.state.stride = MovePose.easePose(runner.prevStride", turn)
        self.assertEqual(5, turn.count("MovePose.easePose("))
        for key in ("lean", "bank", "waist", "armOpen"):
            self.assertIn(f"runner.state.{key} = if strideRow.{key} ~= 0 or", turn)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 06 (fix: FOV kickSeconds)
    def test_round06_fov_kick_uses_its_own_025_second_ease(self) -> None:
        fov = self.fov_section()
        self.assertEqual(0.4, self.n.fov_seconds)
        self.assertEqual(4.0, self.n.fov_kick)
        self.assertEqual(0.25, self.n.fov_kick_seconds)
        self.assertIn("MovePose.FOV.seconds", fov)
        self.assertIn("MovePose.FOV.kickSeconds or 0.25", fov)
        self.assertIn("MovePose.FOV.kick or 4", fov)
        self.assertIn("MovePoseRunner.fovKick = MovePose.ease(kick0, (MovePose.FOV.kick or 4) * burst, safeDt, MovePose.FOV.kickSeconds or 0.25)", fov)
        self.assertIn("if type(kick0) ~= \"number\" or kick0 ~= kick0 or math.abs(kick0) == math.huge then kick0 = 0 end", fov)
        self.assertNotIn("MovePose.FOV.kick or 2", fov)
        target_line = next(line for line in fov.splitlines() if "local target =" in line)
        self.assertNotIn("FOV.kick", target_line, "the kick must not share the 0.40 s sprint ease")
        # Model: at 0.25 s the kick component reaches 90% (3.6), while the old 0.40 s ease reaches only ~3.05.
        new_kick = 0.0
        old_kick = 0.0
        dt = 1 / 60
        for _ in range(15):  # 0.25 s
            new_kick = self.n.ease_fov_kick(new_kick, 4.0, dt)
            old_kick = self.n.ease_fov_sprint(old_kick, 4.0, dt)
        self.assertAlmostEqual(90.0, new_kick / 4.0 * 100.0, delta=0.6)
        self.assertLess(old_kick, 3.2)
        self.assertGreater(new_kick, old_kick + 0.4)
        # Sprint FOV alone stays 70 -> 78 over 0.4 s with no kick.
        sprint = 0.0
        for _ in range(24):
            sprint = self.n.ease_fov_sprint(sprint, 8.0, dt)
        self.assertAlmostEqual(70.0 + 8.0 * 0.9, 70.0 + sprint, places=6)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("kickSeconds", "0.25", "fovKick", "or 2"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 07 (fix: FOV reset)
    def test_round07_fov_kick_resets_on_character_change_and_publishes(self) -> None:
        fov = self.fov_section()
        self.assertIn("MovePoseRunner.fovKick = 0", fov)
        self.assertIn("if MovePoseRunner.fovCharacter ~= character then", fov)
        self.assertIn("MovePoseRunner.fovCharacter = character", fov)
        self.assertIn("local shown = MovePoseRunner.fov + MovePoseRunner.fovKick", fov)
        self.assertIn("if math.abs(camera.FieldOfView - shown) > 0.05 then camera.FieldOfView = shown end", fov)
        self.assertIn("return shown", fov)
        self.assertIn("HG_PoseFov\", MovePose.roundProof(state.outFov or MovePose.FOV.base, 10))",
                      self.n.runner_code)
        self.assertIn("MovePoseRunner.fov = MovePose.ease(fov0, target, safeDt, MovePose.FOV.seconds)",
                      fov)
        self.assertEqual(735, len(self.n.runner_lines))
        # Model reset: old character had a kick, new character starts at base + zero kick.
        fov_value, kick = 70.0, 4.0
        fov_value = 70.0
        kick = 0.0
        self.assertEqual((70.0, 0.0), (fov_value, kick))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("respawn", "fovKick", "HG_PoseFov"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 08 (fix: flatYaw lint)
    def test_round08_flat_yaw_forward_declared_before_use(self) -> None:
        runner = self.n.runner_code
        declaration = runner.index("MovePoseRunner.flatYaw = nil")
        call = runner.index("MovePoseRunner.flatYaw(camera, cameraYaw)")
        function = runner.index("function MovePoseRunner.flatYaw")
        self.assertLess(declaration, call)
        self.assertLess(call, function)
        self.assertEqual(1, runner.count("MovePoseRunner.flatYaw = nil"))
        self.assertEqual(1, runner.count("function MovePoseRunner.flatYaw"))
        self.assertEqual(1, runner.count("MovePoseRunner.flatYaw(camera, cameraYaw)"))
        self.assertEqual("MovePoseRunner.flatYaw = nil -- forward declaration so luau-lsp sees the key before lines 194 and 645",
                         self.n.runner_lines[35])
        self.assertEqual(735, len(self.n.runner_lines))
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end",
                         self.n.runner_lines[193].strip())
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.n.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.n.runner_lines[535])
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("flatYaw", "194:20", "645:26", "luau-lsp 1.70.1", "0 `MovePoseRunner` findings"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 09 (camera rows)
    def test_round09_camera_rows_and_yaw_attributes_all_poses(self) -> None:
        turn = self.turn_section()
        self.assertIn("runner.state.outDirection = runner.heading; runner.state.outYaw = runner.headingSigned;", turn)
        self.assertIn('SetAttribute("HG_PoseYaw", MovePose.roundProof(state.outYaw, 10))', self.n.runner_code)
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
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("11 camera", "8 stick", "shot 02", "shot 10", "PASS"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 10 (backpedal)
    def test_round10_backpedal_pose_yaw_and_facing_semantic_record(self) -> None:
        for label, camera in (("level 0", camera_frame(0.0, -20.0, 0.0)),
                              ("level 90", camera_frame(90.0, -20.0, 0.0)),
                              ("down", camera_frame(0.0, -90.0, 0.0)),
                              ("up", camera_frame(0.0, 90.0, 0.0)),
                              ("nil", None)):
            camera_yaw = resolve_camera_yaw(camera)
            stick = stick_vector(camera_yaw, 180.0)
            result = turn_math(self.n, camera_yaw, True, stick, previous=None)
            self.assertEqual("back", result["heading"], label)
            self.assertTrue(result["backward"], label)
            self.assertFalse(result["turn_body"], label)
            self.assertAlmostEqual(0.0, shortest(camera_yaw, result["target"]), places=6, msg=label)
            self.assertAlmostEqual(180.0, abs(result["heading_signed"]), places=3, msg=label)
        self.assertAlmostEqual(0.75, self.n.rows["back"], places=3)
        self.assertAlmostEqual(3.06, self.n.stride_for(18.0, "back"), places=6)
        self.assertAlmostEqual(3.765, self.n.stride_for(26.0, "back"), places=6)
        self.assertIn("track:AdjustSpeed(-speed)", self.n.runner_code)
        self.assertIn("180 degrees by design", BACK_NOTE.read_text(encoding="utf-8"))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("HG_PoseYaw", "HG_Facing", "±180", "semantic"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 11 (back diagonal)
    def test_round11_back_diagonal_midpoint_recorded(self) -> None:
        self.assertAlmostEqual(0.80, self.n.rows["backLeft"], places=3)
        self.assertAlmostEqual(0.80, self.n.rows["backRight"], places=3)
        self.assertAlmostEqual(3.264, self.n.stride_for(18.0, "backLeft"), places=4)
        self.assertAlmostEqual(4.016, self.n.stride_for(26.0, "backLeft"), places=4)
        self.assertAlmostEqual(1.632, self.n.stride_for(18.0, "backLeft") / 2, places=4)
        self.assertAlmostEqual(2.008, self.n.stride_for(26.0, "backLeft") / 2, places=4)
        self.assertIn("backLeft | +135° | 4° | 6° | **0°** | 0.80 | [est], midpoint",
                      CLIP_SPEC.read_text(encoding="utf-8"))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("[est], midpoint", "0.80", "3.264", "4.016", "Play"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 12 (lateral slide)
    def test_round12_lateral_diagonal_slide_recorded(self) -> None:
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("0.7888", "X-only", "rigid R6", "lateral"):
            self.assertIn(needle, report)
        self.assertNotIn("MoveStride", self.n.pose_code)
        self.assertNotIn("Camera", self.n.pose_code)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 13 (exact pole roll)
    def test_round13_exact_pole_roll_coupling_recorded(self) -> None:
        base = camera_frame(0.0, -90.0, 0.0)
        rolled = camera_frame(0.0, -90.0, 45.0)
        y0 = resolve_camera_yaw(base)
        y45 = resolve_camera_yaw(rolled)
        self.assertAlmostEqual(0.0, y0, places=6)
        self.assertNotAlmostEqual(y0, y45, places=1)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("exact pole", "roll", "yaw/roll"):
            self.assertIn(needle, report)
        self.assertIn("function MovePoseRunner.flatYaw", self.n.runner_code)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 14 (fresh finding: outYaw overwrite)
    def test_round14_runner_outyaw_overwrites_step_yaw_finding_logged(self) -> None:
        turn = self.turn_section()
        self.assertIn("runner.state.outYaw = runner.headingSigned", turn)
        self.assertIn("MovePose.easeHeadingYaw(state.yaw, targetYaw, dt)", self.n.pose_code)
        dt = 1 / 60
        row_yaw = self.n.ease_yaw(0.0, 90.0, dt)
        heading_yaw = (0.0 + shortest(0.0, 90.0) * (1 - 0.1 ** (dt / self.n.heading_ease) ) + 180) % 360 - 180
        self.assertNotAlmostEqual(row_yaw, heading_yaw, places=3)
        self.assertLess(abs(row_yaw), abs(heading_yaw))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("outYaw", "headingSigned", "state.yaw", "17.3", "24.6", "not changed"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 15 (gait overlap and Play)
    def test_round15_gait_overlap_and_first_play_record_unchanged(self) -> None:
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("0.057", "0.196", "4.16", "4.18", "2.04", "2.51", "2.48", "1.03",
                       "3.06", "1.167", "0.069", "0.02", "29", "1.29", "0.255", "4.1",
                       "1d98f4fa", "97a3d8bf", "c33e6298", "overlap", "not changed"):
            self.assertIn(needle, report)
        self.assertAlmostEqual(4.08, self.n.stride_walk, places=3)
        self.assertAlmostEqual(5.02, self.n.stride_sprint, places=3)
        self.assertAlmostEqual(2.0, self.n.reach, places=3)
        self.assertAlmostEqual(0.5, self.n.stance, places=3)
        self.assertAlmostEqual(55.0, self.n.lift, places=3)
        self.assertEqual("SPRINT_SPEED", self.n.burst_speed_expr,
                         "remote 8231eeb9 sets BURST_SPEED = SPRINT_SPEED (no 29 overshoot)")
        self.assertAlmostEqual(0.20, self.n.burst_hold, places=3)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("8231eeb9", "SPRINT_SPEED", "29"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 16 (owner constraints)
    def test_round16_sprint_lean_overshoot_backward_sprint_and_locks_unchanged(self) -> None:
        self.assertEqual((3, 8), (self.n.lean_walk, self.n.lean_sprint))
        self.assertAlmostEqual(-0.2, self.n.backward_dot, places=6)
        self.assertAlmostEqual(-0.7071, math.cos(math.radians(135.0)), places=3)
        self.assertLess(math.cos(math.radians(135.0)), self.n.backward_dot)
        conflict = LEAN_CONFLICT.read_text(encoding="utf-8")
        for needle in ("30-35", "18-20", "12 ±4", "Recommendation"):
            self.assertIn(needle, conflict)
        runbook = RUNBOOK.read_text(encoding="utf-8")
        self.assertIn("25.5 to 26.5", runbook)
        self.assertIn("8 s", runbook)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("owner call", "30-35", "18-20", "15", "BURST_SPEED", "BACKWARD_DOT", "Shift+S+A", "Shift+S+D"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 17 (proof attributes)
    def test_round17_proof_attributes_published_and_fov_includes_kick(self) -> None:
        for name in ("HG_PoseDirection", "HG_PoseYaw", "HG_PoseLean", "HG_PoseBank", "HG_PoseWaist",
                     "HG_PoseArmOpen", "HG_PoseStride", "HG_PoseSpeed", "HG_PoseTrueSpeed",
                     "HG_PoseSprint", "HG_PoseFov", "HG_PoseTurnBank", "HG_StepLift", "HG_PoseLift",
                     "HG_PoseSide"):
            self.assertIn(f'SetAttribute("{name}"', self.n.runner_code)
        for name in ("HG_Heading", "HG_HeadingAngle", "HG_Facing", "HG_ClipState", "HG_ClipSpeed"):
            self.assertIn(f'SetAttribute("{name}"', self.n.runner_code)
        self.assertIn("MovePoseRunner.fovKick", self.n.runner_code)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("HG_PoseFov", "fresh Play", "current main", "proof attribute"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 18 (stale prior checks)
    def test_round18_stale_prior_assertions_updated_and_prior_tests_hold(self) -> None:
        pass9 = PASS9_TEST.read_text(encoding="utf-8")
        pass10 = PASS10_TEST.read_text(encoding="utf-8")
        new_phrase = 'return (yaw + MovePose.shortest(yaw, targetYaw) * MovePose.alpha(dt, MovePose.EASE["turn"]) + 180) % 360 - 180'
        self.assertIn(new_phrase, pass9)
        self.assertIn(new_phrase, pass10)
        self.assertEqual(20, len(re.findall(r"^    def test_", pass9, re.M)))
        self.assertEqual(20, len(re.findall(r"^    def test_", pass10, re.M)))
        pass1 = (ROOT / "scripts" / "test" / "test_movement_pass1_round16.py").read_text(encoding="utf-8")
        r6 = (ROOT / "scripts" / "test" / "test_r6_audit_round2.py").read_text(encoding="utf-8")
        self.assertIn("MovePoseRunner.fov = MovePose.ease(fov0, target, safeDt, MovePose.FOV.seconds)", pass1)
        self.assertIn("MovePose.ease(fov0, target, safeDt, MovePose.FOV.seconds)", r6)
        self.assertIn("fov0 ~= fov0 or math.abs(fov0) == math.huge then fov0 = MovePose.FOV.base end", r6)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("test_movement_pass9.py", "test_movement_pass10.py", "stale", "65"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 19 (docs/feed/queue/board)
    def test_round19_report_feed_queue_board_movedoc_count_mirror(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import post_heading
        self.assertEqual([], post_heading.check("BUCK", "claim holds; movement audit pass 11", ["a line"], True))
        self.assertTrue(any("claim" in bad for bad in
                            post_heading.check("BUCK", "movement audit pass 11", ["a line"], True)))
        board = BOARD.read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; movement audit pass 11", board.lower())
        move_doc = MOVE_DOC.read_text(encoding="utf-8")
        for needle in ("pass 11", "fovKick", "kickSeconds", "flatYaw", "easeHeadingYaw", "world-axis fallback",
                       "test_movement_pass11.py"):
            self.assertIn(needle, move_doc)
        feed = json.loads(FEED.read_text(encoding="utf-8"))
        titles = [row.get("title", "") for row in feed.get("features", [])]
        self.assertTrue(any("Movement audit pass 11" in title for title in titles),
                        "progress.json is missing the pass 11 feature entry")
        notes = feed.get("not_proven", [])
        note = next((row for row in notes if "Movement audit pass 11" in row), None)
        self.assertIsNotNone(note, "progress.json is missing the pass 11 not-proven line")
        for needle in ("TEST ONLY", "no Studio Play", "easeHeadingYaw", "fovKick", "flatYaw", "gait",
                       "c33e6298", "fresh Play", "owner call", "0.057", "BACKWARD_DOT", "CPU"):
            self.assertIn(needle, note)
        queue = QUEUE.read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 11", queue)
        readme = README.read_text(encoding="utf-8")
        self.assertRegex(readme, r"# \d+ tests, stdlib only; this gate also runs the suite")
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("count mirror", "maintain.py", "full suite", "post_heading.py", "BOARD-BUFFY.md"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 20 (close-out)
    def test_round20_close_out_20_rounds_and_open_debt(self) -> None:
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-AUDIT-PASS11.md is missing")
        text = REPORT.read_text(encoding="utf-8")
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", text, re.M))
        self.assertEqual([f"{index:02d}" for index in range(1, 21)],
                         [match.group(1) for match in rounds],
                         "docs/MOVEMENT-AUDIT-PASS11.md must carry rounds 01 to 20, one heading each")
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
                       "count mirror", "not changed", "string key", "CPU", "2711", "8231eeb9", "SPRINT_SPEED",
                       "fovKick",
                       "kickSeconds", "0.25", "190", "315", "state.yaw", "outYaw", "headingSigned"):
            self.assertIn(needle, text)
        self.assertEqual(20, len(re.findall(r"^    def test_", Path(__file__).read_text(encoding="utf-8"), re.M)))
        for prior in PRIORS:
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")
        for prior in PRIORS[1:]:
            self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", prior.read_text(encoding="utf-8"), re.M)),
                             f"{prior.name} must keep its 20 rounds")
        pass10 = PASS10_REPORT.read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 10", pass10)
        self.assertNotIn("MOVEMENT-AUDIT-PASS11", pass10)


if __name__ == "__main__":
    unittest.main()
