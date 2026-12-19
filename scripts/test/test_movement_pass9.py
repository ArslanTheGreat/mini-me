"""Movement audit pass 9 (repo side, R6, TEST ONLY): guards for the 20-round audit.

Starts from the pass 8 new problems: state.yaw now eases the short way toward the
camera-relative row yaw, the runner captures the previous direction angle rows and
MovePoseRunner.turn re-eases lean/bank/waist/armOpen toward the same-frame heading row,
and direct callers without input.heading keep the documented world-axis fallback.
Re-checks the pass 8 and pass 7 fixes, the locked baseline, pinned lines and the
carried open records (exact-pole camera roll, back diagonal 0.80 [est] midpoint,
stride pop, lateral diagonal slide, planted share 0.70, contact separation, swing
sole band, sprint 26 for 8 s, sprint lean conflict). No Studio and no Play claim:
every round is TEST ONLY.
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
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS9.md"
MOVE_DOC = ROOT / "docs" / "MOVE-POSE.md"
CLIP_SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"
LEAN_CONFLICT = ROOT / "docs" / "SPRINT-LEAN-CONFLICT.md"
RUNBOOK = ROOT / "docs" / "MOVEMENT-PLAY-PROOF-R2.md"
BACK_NOTE = ROOT / "docs" / "BACK-REVERSAL-NOTE.md"
FEED = ROOT / "projects" / "hidden-gems" / "progress.json"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"
BOARD = ROOT / "BOARD-BUFFY.md"
PRIORS = [ROOT / "docs" / f"MOVEMENT-AUDIT-PASS{index}.md" for index in range(1, 9)]
ORDER = ["forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight"]
STICK_ANGLES = {"forward": 0.0, "forwardLeft": 45.0, "left": 90.0, "backLeft": 135.0,
                "back": 180.0, "backRight": -135.0, "right": -90.0, "forwardRight": -45.0}
ROW_YAW = {"forward": 0.0, "forwardLeft": 45.0, "left": 90.0, "backLeft": 135.0,
           "back": 180.0, "backRight": -135.0, "right": -90.0, "forwardRight": -45.0}
SYNTH_LEAN = {"forward": 4.0, "forwardLeft": 6.0, "left": 8.0, "backLeft": 5.0,
              "back": 1.0, "backRight": 5.0, "right": 8.0, "forwardRight": 6.0}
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
            name: (float(lean), float(bank), float(waist), float(arm_open))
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


def step_heading_row(numbers: Numbers, move: tuple[float, float, float], heading):
    world_name = direction_for(yaw_of_vector(move[0], move[2]))
    if isinstance(heading, str) and heading in numbers.rows:
        return heading
    return world_name


def stride_tick(numbers: Numbers, state: dict, move: tuple[float, float, float],
                camera_yaw: float, moving: bool, previous: float | None, dt: float = 1 / 60):
    world_name = direction_for(yaw_of_vector(move[0], move[2])) if moving else "forward"
    prev = state["stride"]
    state["stride"] = numbers.ease_pose(state["stride"], numbers.rows[world_name], dt)
    result = turn_math(numbers, camera_yaw, moving, move, previous, dt)
    row = numbers.rows.get(result["heading"], numbers.rows["forward"])
    state["stride"] = numbers.ease_pose(prev, row, dt)
    return state["stride"], result


def angle_tick(numbers: Numbers, state: dict, move: tuple[float, float, float],
               camera_yaw: float, row_table: dict[str, float], dt: float = 1 / 60):
    """One runner tick after pass 9: capture prev rows, step, then turn re-eases to the current row."""
    prev = {key: state[key] for key in ("lean", "bank", "waist", "armOpen")}
    prev_stride = state["stride"]
    selected = step_heading_row(numbers, move, state.get("heading"))
    for key in ("lean", "bank", "waist", "armOpen"):
        state[key] = numbers.ease_pose(state[key], row_table[selected], dt)
    state["stride"] = numbers.ease_pose(state["stride"], numbers.rows[selected], dt)
    result = turn_math(numbers, camera_yaw, True, move, state.get("heading_signed"), dt)
    for key in ("lean", "bank", "waist", "armOpen"):
        state[key] = numbers.ease_pose(prev[key], row_table[result["heading"]], dt)
    state["stride"] = numbers.ease_pose(prev_stride, numbers.rows[result["heading"]], dt)
    state["direction"] = result["heading"]
    state["heading"] = result["heading"]
    state["heading_signed"] = result["heading_signed"]
    return result


def old_angle_tick(numbers: Numbers, state: dict, move: tuple[float, float, float],
                   camera_yaw: float, row_table: dict[str, float], dt: float = 1 / 60):
    """Pass 8 control: step eases the previous heading row and turn does not re-ease."""
    selected = step_heading_row(numbers, move, state.get("heading"))
    for key in ("lean", "bank", "waist", "armOpen"):
        state[key] = numbers.ease_pose(state[key], row_table[selected], dt)
    result = turn_math(numbers, camera_yaw, True, move, state.get("heading_signed"), dt)
    state["direction"] = result["heading"]
    state["heading"] = result["heading"]
    state["heading_signed"] = result["heading_signed"]
    return result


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
        phase = numbers.gait_phase(phase, step, speed, direction)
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


class MovementPass9Test(unittest.TestCase):
    def setUp(self) -> None:
        self.n = Numbers()
        self.runner_lines = self.n.runner_lines

    def turn_section(self) -> str:
        turn = self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.turn"):]
        return turn[:turn.index("function MovePoseRunner.walkReverse")]

    def tick_section(self) -> str:
        return self.n.runner_code[self.n.runner_code.index("function MovePoseRunner.tick"):]

    # ------------------------------------------------------------------ round 01
    def test_tree_baseline_and_prior_records_stay_intact(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note),
                         "the locked movement baseline (walk 18, sprint 26, turn, walkReverse, "
                         "rigidity, walk clip id) must stay unchanged")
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

    # ------------------------------------------------------------------ round 02
    def test_pass8_direction_row_fix_holds_across_cameras(self) -> None:
        self.assertIn('if type(input.heading) == "string" and MovePose.ANGLES[input.heading] then',
                      self.n.pose_code)
        self.assertIn("state.direction = input.heading", self.n.pose_code)
        self.assertIn("local targetYaw = MovePose.ANGLES[input.heading].yaw", self.n.pose_code)
        step = self.n.pose_code[self.n.pose_code.index("function MovePose.step"):self.n.pose_code.index("MovePose.STEP_LIFT")]
        self.assertLess(step.index("local name, yaw = MovePose.directionOf(input.moveX, input.moveZ)"),
                        step.index('if type(input.heading) == "string" and MovePose.ANGLES[input.heading] then'))
        self.assertLess(step.index('if type(input.heading) == "string" and MovePose.ANGLES[input.heading] then'),
                        step.index("local angles = MovePose.ANGLES[state.direction]"))
        guarded = [index for index, line in enumerate(self.n.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded,
                         "the guarded MovePose turn lines must keep their line numbers and text")
        override_line = next(index for index, line in enumerate(self.n.pose_lines, 1)
                             if 'if type(input.heading) == "string"' in line)
        self.assertGreater(override_line, max(guarded))
        tick = self.tick_section()
        self.assertIn("heading = runner.heading", tick)
        self.assertIn("MovePose.step(runner.state, { moveX = moveX, moveZ = moveZ, heading = runner.heading,",
                      tick)
        self.assertIn("runner.state.direction = runner.heading;", self.turn_section())
        for label, camera in ALL_CAMERAS:
            camera_yaw = resolve_camera_yaw(camera)
            for name, angle in STICK_ANGLES.items():
                move = stick_vector(camera_yaw, angle)
                state = {"stride": 1.0, "lean": 0.0, "bank": 0.0, "waist": 0.0, "armOpen": 0.0,
                         "heading": None, "heading_signed": None, "direction": None}
                result = None
                for _ in range(240):
                    result = angle_tick(self.n, state, move, camera_yaw, SYNTH_LEAN)
                self.assertEqual(name, state["direction"], f"{label} {name}")
                self.assertAlmostEqual(self.n.rows[name], state["stride"], places=4, msg=f"{label} {name}")
        move = stick_vector(90.0, 0.0)
        self.assertEqual("forward", step_heading_row(self.n, move, "forward"))
        self.assertEqual("left", step_heading_row(self.n, move, None))
        self.assertAlmostEqual(1.00, self.n.rows[step_heading_row(self.n, move, "forward")], places=3)
        self.assertAlmostEqual(0.85, self.n.rows[step_heading_row(self.n, move, None)], places=3)

    # ------------------------------------------------------------------ round 03 (fix: state.yaw ease)
    def test_state_yaw_eases_short_way_after_override(self) -> None:
        self.assertIn("local targetYaw = MovePose.ANGLES[input.heading].yaw", self.n.pose_code)
        self.assertIn('state.yaw = MovePose.easeHeadingYaw(state.yaw, targetYaw, dt)', self.n.pose_code)
        self.assertIn('return (yaw + MovePose.shortest(yaw, targetYaw) * MovePose.alpha(dt, MovePose.EASE["turn"]) + 180) % 360 - 180',
                      self.n.pose_code)
        self.assertNotIn("state.yaw = MovePose.ANGLES[input.heading].yaw", self.n.pose_code,
                         "the pass 8 one-frame yaw snap must be gone")
        override_start = self.n.pose_code.index('if type(input.heading) == "string" and MovePose.ANGLES[input.heading] then')
        step = self.n.pose_code[self.n.pose_code.index("function MovePose.step"):self.n.pose_code.index("MovePose.STEP_LIFT")]
        block = step[step.index('if type(input.heading) == "string" and MovePose.ANGLES[input.heading] then'):]
        block = block[:block.index("local angles = MovePose.ANGLES[state.direction]")]
        for line in block.splitlines():
            self.assertNotRegex(line, TURN_GUARD, f"guarded token on new MovePose line: {line}")
        self.assertIn("state.direction = input.heading", block)
        self.assertIn("local targetYaw = MovePose.ANGLES[input.heading].yaw", block)
        self.assertLess(block.index("state.direction = input.heading"), block.index("local targetYaw"))
        self.assertLess(block.index("local targetYaw"), block.index("state.yaw = MovePose.easeHeadingYaw"))
        self.assertAlmostEqual(0.18, self.n.ease_turn, places=6)
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))
        self.assertTrue(override_start > 0)

    # ------------------------------------------------------------------ round 04 (fix: same-frame angle rows)
    def test_runner_angle_rows_target_same_frame_heading_row(self) -> None:
        tick = self.tick_section()
        capture = ("runner.clip = clipState; runner.prevLean = runner.state.lean; "
                   "runner.prevBank = runner.state.bank; runner.prevWaist = runner.state.waist; "
                   "runner.prevArmOpen = runner.state.armOpen")
        self.assertIn(capture, tick)
        self.assertLess(tick.index(capture), tick.index("runner.prevStride = runner.state.stride; MovePose.step(runner.state"))
        self.assertIn("runner.prevStride = runner.state.stride; MovePose.step(runner.state", tick)
        turn = self.turn_section()
        for needle in (
            "runner.state.outStride = runner.state.stride; runner.state.direction = runner.heading;",
            "runner.state.lean = if strideRow.lean ~= 0 or (runner.prevLean or runner.state.lean) ~= 0 then MovePose.easePose(runner.prevLean or runner.state.lean, strideRow.lean, dt) else 0;",
            "runner.state.bank = if strideRow.bank ~= 0 or (runner.prevBank or runner.state.bank) ~= 0 then MovePose.easePose(runner.prevBank or runner.state.bank, strideRow.bank, dt) else 0;",
            "runner.state.waist = if strideRow.waist ~= 0 or (runner.prevWaist or runner.state.waist) ~= 0 then MovePose.easePose(runner.prevWaist or runner.state.waist, strideRow.waist, dt) else 0;",
            "runner.state.armOpen = if strideRow.armOpen ~= 0 or (runner.prevArmOpen or runner.state.armOpen) ~= 0 then MovePose.easePose(runner.prevArmOpen or runner.state.armOpen, strideRow.armOpen, dt) else 0",
        ):
            self.assertIn(needle, turn)
        self.assertLess(turn.index("runner.state.direction = runner.heading"),
                        turn.index("runner.state.lean = if strideRow.lean"))
        self.assertLess(turn.index("runner.state.armOpen = if strideRow.armOpen"), turn.index("return angle"))
        self.assertEqual(735, len(self.runner_lines))
        # Synthetic nonzero row control: camera yaw 90 W reads world left in step, heading forward in turn.
        move = stick_vector(90.0, 0.0)
        dt = 1 / 60
        state_new = {"stride": 1.0, "lean": 0.0, "bank": 0.0, "waist": 0.0, "armOpen": 0.0,
                     "heading": None, "heading_signed": None, "direction": None}
        state_old = dict(state_new)
        angle_tick(self.n, state_new, move, 90.0, SYNTH_LEAN, dt)
        old_angle_tick(self.n, state_old, move, 90.0, SYNTH_LEAN, dt)
        self.assertEqual("forward", state_new["direction"])
        self.assertAlmostEqual(self.n.ease_pose(0.0, SYNTH_LEAN["forward"], dt), state_new["lean"], places=9,
                               msg="same-frame target is the current heading row (forward 4)")
        self.assertAlmostEqual(self.n.ease_pose(0.0, SYNTH_LEAN["left"], dt), state_old["lean"], places=9,
                               msg="old control targets the previous/world row (left 8)")
        self.assertNotAlmostEqual(state_new["lean"], state_old["lean"], places=3)
        # Pass 22 restored the direction rows, so a settled pose reads that direction row's lean.
        for _, camera in ALL_CAMERAS:
            camera_yaw = resolve_camera_yaw(camera)
            for name, angle in STICK_ANGLES.items():
                move = stick_vector(camera_yaw, angle)
                state = {"stride": 1.0, "lean": 0.0, "bank": 0.0, "waist": 0.0, "armOpen": 0.0,
                         "heading": None, "heading_signed": None, "direction": None}
                rows = {key: self.n.row_angles[key][0] for key in ORDER}
                for _ in range(60):
                    angle_tick(self.n, state, move, camera_yaw, rows)
                self.assertEqual(name, state["direction"], f"{name} {camera}")
                self.assertAlmostEqual(self.n.row_angles[name][0], state["lean"], places=2, msg=f"{name} {camera}")
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))

    # ------------------------------------------------------------------ round 05 (documented fallback)
    def test_direct_callers_without_heading_keep_world_axis_fallback(self) -> None:
        header = self.n.pose_text[self.n.pose_text.index("-- One frame."):self.n.pose_text.index("function MovePose.step")]
        self.assertIn("heading", header)
        self.assertIn("world-axis directionOf row is the fallback for direct callers", header)
        self.assertEqual(2, len([line for line in header.splitlines() if line.startswith("--") and "One frame" in line or "row from the runner" in line]))
        for name, angle in STICK_ANGLES.items():
            move = stick_vector(0.0, angle)
            self.assertEqual(name, step_heading_row(self.n, move, None))
            self.assertEqual(direction_for(yaw_of_vector(move[0], move[2])), step_heading_row(self.n, move, None))
            self.assertEqual(name, step_heading_row(self.n, move, name))
        move = stick_vector(90.0, 0.0)
        self.assertEqual("left", step_heading_row(self.n, move, None))
        self.assertEqual("left", step_heading_row(self.n, move, "bogus"))
        self.assertEqual("left", step_heading_row(self.n, move, ""))
        self.assertEqual("left", step_heading_row(self.n, move, 5))
        self.assertEqual("forward", step_heading_row(self.n, move, "forward"))
        # Direct caller yaw target is the world row yaw and eases toward it, not a snap.
        world_yaw = yaw_of_vector(move[0], move[2])
        self.assertAlmostEqual(90.0, world_yaw, places=6)
        eased = self.n.ease_yaw(0.0, world_yaw, 1 / 60)
        self.assertGreater(eased, 0.0)
        self.assertLess(eased, world_yaw)
        self.assertIn("world-axis fallback", REPORT.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------ round 06 (yaw ease proof)
    def test_yaw_ease_reaches_ninety_percent_and_wraps_short_way(self) -> None:
        dt = 1 / 60
        self.assertAlmostEqual(90.0, 100.0 * (1 - 0.1 ** (self.n.ease_turn / self.n.ease_turn)), places=6)
        yaw = 0.0
        for _ in range(240):
            yaw = self.n.ease_yaw(yaw, 90.0, dt)
        self.assertAlmostEqual(90.0, yaw, places=3)
        yaw = 0.0
        for _ in range(11):
            yaw = self.n.ease_yaw(yaw, 90.0, dt)
        self.assertGreater(yaw, 0.0)
        self.assertLess(yaw, 90.0)
        # Short way across the 180 degree seam and from -90 to back 180 (90 degrees, not 270).
        self.assertAlmostEqual(20.0, shortest(170.0, -170.0), places=6)
        self.assertAlmostEqual(90.0, abs(shortest(-90.0, 180.0)), places=6)
        wrapped = self.n.ease_yaw(170.0, -170.0, dt)
        self.assertLess(abs(shortest(-170.0, wrapped)), abs(shortest(-170.0, 170.0)))
        back = self.n.ease_yaw(-90.0, 180.0, dt)
        self.assertLess(back, -90.0)
        self.assertGreater(back, -180.0)
        self.assertLess(abs(shortest(180.0, back)), 90.0)
        # Old snap control jumped in one frame.
        self.assertEqual(180.0, ROW_YAW["back"] - ROW_YAW["forward"])
        self.assertAlmostEqual(45.0, ROW_YAW["forwardLeft"], places=6)
        for camera in (None, camera_frame(0.0, -20.0), camera_frame(90.0, -20.0),
                       camera_frame(0.0, -90.0), camera_frame(0.0, 90.0)):
            camera_yaw = resolve_camera_yaw(camera)
            for name, angle in STICK_ANGLES.items():
                move = stick_vector(camera_yaw, angle)
                result = turn_math(self.n, camera_yaw, True, move, previous=None)
                state_yaw = 0.0 if name != "back" else -90.0
                target = ROW_YAW[name] if name != "back" else 180.0
                for _ in range(240):
                    state_yaw = self.n.ease_yaw(state_yaw, target, dt)
                self.assertAlmostEqual(0.0, shortest(target, state_yaw), places=3, msg=f"{camera} {name}")
                self.assertEqual(name, result["heading"])

    # ------------------------------------------------------------------ round 07 (single ease rate)
    def test_single_ease_per_frame_and_pose_rate(self) -> None:
        dt = 1 / 60
        self.assertAlmostEqual(0.30, self.n.pose_enter, places=6)
        self.assertAlmostEqual(0.35, self.n.pose_leave, places=6)
        move = stick_vector(0.0, 90.0)
        state = {"stride": 1.0, "lean": 0.0, "bank": 0.0, "waist": 0.0, "armOpen": 0.0,
                 "heading": None, "heading_signed": None, "direction": None}
        angle_tick(self.n, state, move, 0.0, SYNTH_LEAN, dt)
        expected = self.n.ease_pose(0.0, SYNTH_LEAN["left"], dt)
        self.assertAlmostEqual(expected, state["lean"], places=9)
        self.assertAlmostEqual(expected, 0.0 + SYNTH_LEAN["left"] * (1 - 0.1 ** (dt / 0.30)), places=9)
        previous = state["lean"]
        for _ in range(120):
            angle_tick(self.n, state, move, 0.0, SYNTH_LEAN, dt)
            self.assertAlmostEqual(self.n.ease_pose(previous, SYNTH_LEAN["left"], dt), state["lean"], places=9)
            self.assertGreaterEqual(state["lean"], previous)
            self.assertLessEqual(state["lean"], SYNTH_LEAN["left"])
            previous = state["lean"]
        self.assertAlmostEqual(SYNTH_LEAN["left"], state["lean"], places=3)
        # Leaving a bigger row to a smaller target uses the 0.35 s leave rate.
        leave_table = dict(SYNTH_LEAN)
        leave_table["left"] = 2.0
        state["heading"] = "left"
        state["heading_signed"] = 90.0
        move_forward = stick_vector(0.0, 0.0)
        before = state["lean"]
        result = angle_tick(self.n, state, move_forward, 0.0, leave_table, dt)
        target = leave_table[result["heading"]]
        self.assertLess(abs(target), abs(before))
        self.assertAlmostEqual(self.n.ease_pose(before, target, dt), state["lean"], places=9)
        self.assertAlmostEqual(before + (target - before) * (1 - 0.1 ** (dt / 0.35)),
                               state["lean"], places=9)

    # ------------------------------------------------------------------ round 08 (stride path unchanged)
    def test_pass6_stride_ease_path_unchanged(self) -> None:
        tick = self.tick_section()
        self.assertIn("runner.prevStride = runner.state.stride; MovePose.step(runner.state", tick)
        turn = self.turn_section()
        self.assertIn("local strideRow = MovePose.ANGLES[runner.heading] or MovePose.ANGLES.forward", turn)
        self.assertIn("runner.state.stride = MovePose.easePose(runner.prevStride or runner.state.stride, strideRow.stride, dt)", turn)
        self.assertIn("runner.state.outStride = runner.state.stride", turn)
        for label, camera in ALL_CAMERAS:
            camera_yaw = resolve_camera_yaw(camera)
            for name, angle in STICK_ANGLES.items():
                move = stick_vector(camera_yaw, angle)
                state = {"stride": 1.0, "heading": None, "heading_signed": None, "direction": None}
                result = None
                for _ in range(240):
                    stride, result = stride_tick(self.n, state, move, camera_yaw, True, state["heading_signed"])
                    state["heading_signed"] = result["heading_signed"]
                self.assertEqual(name, result["heading"], f"{label} {name}")
                self.assertAlmostEqual(self.n.rows[name], stride, places=4, msg=f"{label} {name}")
        move = stick_vector(0.0, 90.0)
        previous = self.n.rows["left"]
        state = {"stride": 1.0, "heading": None, "heading_signed": None, "direction": None}
        for _ in range(120):
            stride, result = stride_tick(self.n, state, move, 0.0, True, state["heading_signed"])
            state["heading_signed"] = result["heading_signed"]
        self.assertEqual("left", result["heading"])
        previous = stride
        for frame in range(120):
            stride, result = stride_tick(self.n, state, move, 90.0, True, state["heading_signed"])
            state["heading_signed"] = result["heading_signed"]
            self.assertLessEqual(abs(stride - previous), 0.12, f"stride jump frame {frame}")
            self.assertGreaterEqual(stride, min(self.n.rows.values()) - 1e-9)
            self.assertLessEqual(stride, max(self.n.rows.values()) + 1e-9)
            previous = stride
        self.assertIn('character:GetAttribute("HG_PoseDirection")', self.n.stride_code)
        self.assertNotIn('character:GetAttribute("HG_PoseStride")', self.n.stride_code)

    # ------------------------------------------------------------------ round 09 (pass 7 HG_PoseYaw)
    def test_pass7_pose_yaw_fix_holds_in_all_camera_poses(self) -> None:
        turn = self.turn_section()
        self.assertIn("runner.state.outDirection = runner.heading; runner.state.outYaw = runner.headingSigned;", turn)
        self.assertLess(turn.index("runner.state.outDirection = runner.heading"),
                        turn.index("runner.state.outYaw = runner.headingSigned"))
        self.assertLess(turn.index("runner.state.outYaw = runner.headingSigned"),
                        turn.index("runner.state.outStride = runner.state.stride"))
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
        cases = [(90.0, 0.0, 90.0, 0.0), (90.0, 45.0, 135.0, 45.0),
                 (90.0, 90.0, 180.0, 90.0), (90.0, 180.0, -90.0, 180.0)]
        for camera_yaw, angle, old_world_yaw, new_heading_yaw in cases:
            move = stick_vector(camera_yaw, angle)
            self.assertAlmostEqual(old_world_yaw, yaw_of_vector(move[0], move[2]), places=3)
            result = turn_math(self.n, camera_yaw, True, move, previous=None)
            self.assertAlmostEqual(new_heading_yaw, abs(result["heading_signed"]), places=3)
            self.assertGreater(abs(shortest(old_world_yaw, new_heading_yaw)), 44.0)

    # ------------------------------------------------------------------ round 10 (exact pole roll)
    def test_camera_roll_at_exact_pole_recorded_not_changed(self) -> None:
        base_look, _ = camera_frame(30.0, -40.0, 0.0)
        for roll in (0.0, 30.0, 90.0, -45.0):
            look, up = camera_frame(30.0, -40.0, roll)
            for axis in range(3):
                self.assertAlmostEqual(base_look[axis], look[axis], places=9)
            self.assertAlmostEqual(30.0, resolve_camera_yaw((look, up)), places=6)
        down, up_axis = (0.0, -1.0, 0.0), (0.0, 1.0, 0.0)
        for roll in (0.0, 30.0, 45.0, 90.0, -90.0):
            look_d, up_d = camera_frame(0.0, -90.0, roll)
            self.assertAlmostEqual(roll, flat_yaw(look_d, up_d, 37.5), places=6)
            look_u, up_u = camera_frame(0.0, 90.0, roll)
            self.assertAlmostEqual(-roll, flat_yaw(look_u, up_u, 37.5), places=6)
        self.assertAlmostEqual(0.0, resolve_camera_yaw(camera_frame(0.0, -89.94, 45.0)), places=4)
        self.assertAlmostEqual(45.0, resolve_camera_yaw(camera_frame(0.0, -90.0, 45.0)), places=6)
        for bad in ("RightVector", "roll", "Roll"):
            self.assertNotIn(bad, self.n.runner_code, f"unexpected roll code: {bad}")
        self.assertIn("exact pole", REPORT.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------ round 11 (strafes)
    def test_strafes_keep_stock_clip_and_camera_relative_rows(self) -> None:
        self.assertEqual(0.5, self.n.along_share)
        self.assertEqual(10.0, self.n.side_lean)
        self.assertIn("math.abs(signed) < magnitude * MoveStride.ALONG_SHARE", self.n.stride_code)
        for label, camera in ALL_CAMERAS:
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
                self.assertLess(projection, self.n.along_share)
                self.assertAlmostEqual(math.sin(math.radians(angle)), publish_side(stick, camera),
                                       places=6, msg=f"{label} {name}")
                self.assertEqual(name, step_heading_row(self.n, stick, name))
                self.assertAlmostEqual(0.85, self.n.rows[name], places=3)
        self.assertNotIn("MovePose.ease", self.n.stride_code)

    # ------------------------------------------------------------------ round 12 (backpedal)
    def test_backpedal_180_and_walkreverse_unchanged(self) -> None:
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
            self.assertAlmostEqual(180.0, abs(shortest(result["target"], result["travel"])), places=6)
            self.assertAlmostEqual(0.0, publish_side(stick, camera), places=6, msg=label)
            self.assertAlmostEqual(180.0, abs(result["heading_signed"]), places=3, msg=label)
            self.assertEqual("back", step_heading_row(self.n, stick, "back"))
        self.assertIn("track:AdjustSpeed(-speed)", self.n.runner_code)
        self.assertAlmostEqual(0.75, self.n.rows["back"], places=3)
        self.assertAlmostEqual(3.06, self.n.stride_for(18.0, "back"), places=6)
        self.assertAlmostEqual(3.765, self.n.stride_for(26.0, "back"), places=6)
        self.assertEqual(0.12, self.n.heading_ease)
        self.assertIn("180 degrees by design", BACK_NOTE.read_text(encoding="utf-8"))
        report = REPORT.read_text(encoding="utf-8")
        self.assertIn("±180", report)
        self.assertIn("HG_Facing", report)

    # ------------------------------------------------------------------ round 13 (planted and separation)
    def test_planted_foot_lock_and_scaled_separation_unchanged(self) -> None:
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
                    self.assertGreaterEqual(share, 0.999, f"{direction} {speed} {dt}")
                    self.assertLessEqual(worst, 1e-6, f"{direction} {speed} {dt}")
        expected = {
            ("forward", 18.0): (4.08, 2.04), ("forward", 26.0): (5.02, 2.51),
            ("forwardLeft", 18.0): (3.876, 1.938), ("forwardLeft", 26.0): (4.769, 2.3845),
            ("back", 18.0): (3.06, 1.53), ("back", 26.0): (3.765, 1.8825),
            ("backLeft", 18.0): (3.264, 1.632), ("backLeft", 26.0): (4.016, 2.008),
        }
        for (direction, speed), (stride, separation) in expected.items():
            self.assertAlmostEqual(stride, self.n.stride_for(speed, direction), places=4)
            stride_now = self.n.stride_for(speed, direction)
            ahead, _ = self.n.foot_at(0.0, stride_now)
            behind, _ = self.n.foot_at(self.n.stance, stride_now)
            self.assertAlmostEqual(separation, ahead - behind, places=4)
        strafe = abs(math.cos(math.radians(90.0 - side)))
        self.assertAlmostEqual(0.1736, strafe, places=3)
        self.assertAlmostEqual(0.7888, abs(math.sin(math.radians(135.0 - side * math.sin(math.radians(135.0))))),
                               places=3)
        self.assertLess(strafe, self.n.along_share)

    # ------------------------------------------------------------------ round 14 (cadence)
    def test_cadence_rows_stay_travel_line_phase_rate(self) -> None:
        self.assertIn("(magnitude / step) / MovePose.cycleDistance(speed, direction)",
                      self.n.stride_code)
        self.assertNotIn("MovePose.cadenceFor(speed, direction)", self.n.stride_code)
        driven = [
            ("forward", 4.41, 5.18),
            ("forwardLeft", 4.64, 5.45),
            ("forwardRight", 4.64, 5.45),
            ("back", 5.88, 6.91),
            ("backLeft", 5.51, 6.47),
            ("backRight", 5.51, 6.47),
        ]
        for direction, walk_expected, sprint_expected in driven:
            for speed, expected in ((18.0, walk_expected), (26.0, sprint_expected)):
                dt = 1 / 60
                distance = speed * dt
                stride = self.n.stride_for(speed, direction)
                signed = (-distance if direction in ("back", "backLeft", "backRight")
                          else distance)
                phase = self.n.gait_phase(0.0, abs(signed), speed, direction)
                self.assertAlmostEqual(phase, (distance / stride) % 1, places=9)
                measured = abs(distance / stride) / dt
                published = speed / stride
                self.assertAlmostEqual(measured, published, places=6, msg=f"{direction} {speed}")
                self.assertAlmostEqual(expected, published, delta=0.02, msg=f"{direction} {speed}")
        self.assertAlmostEqual(6.47, 26 / self.n.stride_for(26, "backLeft"), delta=0.01)

    # ------------------------------------------------------------------ round 15 (foot sweep and sole)
    def test_foot_sweep_seam_and_swing_sole_band(self) -> None:
        peaks = {}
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
                        self.assertLess(abs(offset - previous_forward), 0.05)
                    previous_forward = offset
                for index in range(200, -1, -1):
                    q = index / 200
                    offset, _share = self.n.foot_at(q, stride)
                    if previous_backward is not None:
                        self.assertLess(abs(offset - previous_backward), 0.05)
                    previous_backward = offset
                self.assertAlmostEqual(stride / 4, maximum, places=6)
                self.assertLess(maximum, self.n.reach)
                self.assertLess(max_angle, 90.0)
                near_end, near_lift = self.n.foot_at(0.999999, stride)
                self.assertLess(abs(near_end - ahead), 0.01)
                self.assertLess(near_lift, 0.001)
                peak, max_angle = self.n.sole_rise(direction, speed)
                self.assertGreaterEqual(peak, 0.88, f"{direction} {speed}")
                self.assertLessEqual(peak, 1.18, f"{direction} {speed}")
                self.assertLess(max_angle, 90.0)
                peaks[(direction, speed)] = peak
        self.assertAlmostEqual(1.255, self.n.stride_for(26.0, "forward") / 4, places=3)
        self.assertAlmostEqual(1.167, peaks[("forward", 26.0)], places=3)
        self.assertAlmostEqual(0.967, peaks[("back", 18.0)], places=3)
        self.assertAlmostEqual(0.013, 1.18 - peaks[("forward", 26.0)], places=3)
        self.assertIn("1.03 ±0.15", RUNBOOK.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------ round 16 (stride pop and est)
    def test_stride_pop_and_back_diagonal_estimate_recorded(self) -> None:
        walk_forward = self.n.stride_for(18.0, "forward")
        walk_back = self.n.stride_for(18.0, "back")
        sprint_forward = self.n.stride_for(26.0, "forward")
        sprint_back = self.n.stride_for(26.0, "back")
        walk_back_left = self.n.stride_for(18.0, "backLeft")
        self.assertAlmostEqual(0.255, walk_forward / 4 - walk_back / 4, places=3)
        self.assertAlmostEqual(0.314, sprint_forward / 4 - sprint_back / 4, places=3)
        self.assertAlmostEqual(0.204, walk_forward / 4 - walk_back_left / 4, places=3)
        self.assertAlmostEqual(0.80, self.n.rows["backLeft"], places=3)
        self.assertAlmostEqual(0.80, self.n.rows["backRight"], places=3)
        self.assertIn("backLeft | +135° | 0° | 0° | **0°** | 0.80 | [est], midpoint",
                      CLIP_SPEC.read_text(encoding="utf-8"))
        self.assertNotIn("MovePose.ease", self.n.stride_code)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("stride pop", "back diagonal", "[est], midpoint", "0.255", "0.314"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 17 (order, scope, lean)
    def test_attribute_order_pinned_lines_scope_and_sprint_lean(self) -> None:
        tick = self.tick_section()
        turn_at = tick.index("MovePoseRunner.turn(runner, moveX, moveZ, dt)")
        walk_at = tick.index("MovePoseRunner.walkReverse(runner)")
        publish_at = tick.index("publish(runner.character, runner.state)")
        for needle in ('SetAttribute("HG_Heading",', 'SetAttribute("HG_HeadingAngle",', 'SetAttribute("HG_Facing",'):
            at = tick.index(needle)
            self.assertGreater(at, turn_at)
            self.assertGreater(at, walk_at)
            self.assertLess(at, publish_at)
        turn = self.turn_section()
        order = ["runner.state.outDirection = runner.heading",
                 "runner.state.outYaw = runner.headingSigned",
                 "runner.state.outStride = runner.state.stride",
                 "runner.state.direction = runner.heading",
                 "runner.state.lean = if strideRow.lean",
                 "runner.state.bank = if strideRow.bank",
                 "runner.state.waist = if strideRow.waist",
                 "runner.state.armOpen = if strideRow.armOpen",
                 "return angle"]
        positions = [turn.index(item) for item in order]
        self.assertEqual(sorted(positions), positions, "turn attribute/angle order changed")
        self.assertEqual(735, len(self.runner_lines))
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
        for bad in ("Left Leg", "Right Leg", "Shoulder", "Neck", "LoadAnimation",
                    "Instance.new", "rbxassetid", "Camera", "WalkSpeed"):
            self.assertNotIn(bad, self.n.stride_code)
        for gone in (".C0 =", ".Transform ="):
            self.assertNotIn(gone, self.n.runner_code)
        for bad in ("Instance.new", "LoadAnimation", "WalkSpeed", "FieldOfView"):
            self.assertNotIn(bad, turn)
        self.assertNotIn("Camera", self.n.pose_code)
        self.assertEqual((3, 8), (self.n.lean_walk, self.n.lean_sprint))
        conflict = LEAN_CONFLICT.read_text(encoding="utf-8")
        for needle in ("30-35", "18-20", "12 ±4", "Recommendation"):
            self.assertIn(needle, conflict)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("owner call", "30-35", "18-20", "15", "sprint lean"):
            self.assertIn(needle, report)
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))

    # ------------------------------------------------------------------ round 18 (sprint and FOV)
    def test_sprint_26_for_8s_and_fov_source_unchanged(self) -> None:
        self.assertEqual(26.0, self.n.sprint)
        self.assertEqual(25.5, self.n.sprint_gear)
        self.assertEqual((70.0, 78.0, 0.4), self.n.fov)
        self.assertIn("MovePoseRunner.easeFov", self.n.runner_code)
        self.assertNotIn("FieldOfView", self.n.stride_code)
        self.assertNotIn("FieldOfView", self.n.pose_code)
        moves = code(PLAYER_MOVES.read_text(encoding="utf-8"))
        self.assertIn("local SPRINT_SPEED = Config.sprintSpeed or 26", moves)
        self.assertIn("local BURST_SPEED = SPRINT_SPEED", moves)
        self.assertNotIn("BURST_SPEED = SPRINT_SPEED + 3", moves)
        self.assertIn("local BURST_HOLD = 0.20", moves)
        runbook = RUNBOOK.read_text(encoding="utf-8")
        self.assertIn("25.5 to 26.5", runbook)
        self.assertIn("8 s", runbook)
        self.assertIn("sprint 26 for 8 s", REPORT.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------ round 19 (docs, feed, queue, board)
    def test_docs_report_feed_queue_board_and_claim_rule(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import post_heading
        self.assertEqual([], post_heading.check("BUCK", "claim holds; movement audit pass 9", ["a line"], True))
        self.assertTrue(any("claim" in bad for bad in
                            post_heading.check("BUCK", "movement audit pass 9", ["a line"], True)))
        board = BOARD.read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        for needle in ("BOARD-BOOFY.md", "SAVE-LOCK.md"):
            self.assertTrue((ROOT / needle).is_file(), f"{needle} is missing")
        self.assertTrue(any(SRC.rglob("RusticShapes.luau")) or
                        any((ROOT / "projects").rglob("RusticShapes.luau")),
                        "RusticShapes.luau is missing")
        move_doc = MOVE_DOC.read_text(encoding="utf-8")
        for needle in ("screen-up axis", "LookVector.Y", "world forward (yaw 0)",
                       "HG_PoseSide", "after `turn` and `walkReverse`", "back-left sprint 6.47",
                       "[est], midpoint", "HG_PoseStride", "HG_PoseYaw", "camera-relative eased heading",
                       "input.heading", "one-frame", "state.yaw", 'MovePose.EASE["turn"]',
                       "world-axis fallback", "prevLean"):
            self.assertIn(needle, move_doc)
        feed = json.loads(FEED.read_text(encoding="utf-8"))
        titles = [row.get("title", "") for row in feed.get("features", [])]
        self.assertTrue(any("Movement audit pass 9" in title for title in titles),
                        "progress.json is missing the pass 9 feature entry")
        notes = feed.get("not_proven", [])
        pass9_note = next((row for row in notes if "Movement audit pass 9" in row), None)
        self.assertIsNotNone(pass9_note, "progress.json is missing the pass 9 not-proven line")
        for needle in ("no Studio Play", "exact pole", "HG_PoseYaw", "owner call", "[est], midpoint",
                       "stride pop", "0.70", "2.04", "26 for 8 s", "input.heading", "one-frame",
                       "prevLean", "state.yaw", "short way"):
            self.assertIn(needle, pass9_note)
        queue = QUEUE.read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 9", queue)
        pass8 = PRIORS[7].read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 8", pass8)
        self.assertNotIn("Movement audit pass 9", pass8)

    # ------------------------------------------------------------------ round 20 (close-out)
    def test_pass9_report_record_and_close_out(self) -> None:
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-AUDIT-PASS9.md is missing")
        text = REPORT.read_text(encoding="utf-8")
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", text, re.M))
        self.assertEqual([f"{index:02d}" for index in range(1, 21)],
                         [match.group(1) for match in rounds],
                         "docs/MOVEMENT-AUDIT-PASS9.md must carry rounds 01 to 20, one heading each")
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label, block, f"round {match.group(1)} is missing {label}")
        for needle in ("5fd3aaea", "BASELINE OK", "BOARD-BOOFY.md", "owner call", "30-35",
                       "18-20", "15", "[est], midpoint", "no Studio Play", "flatYaw",
                       "exact pole", "HG_PoseStride", "camera roll", "attribute lag",
                       "stride pop", "HG_PoseYaw", "0.7888", "0.70", "2.04", "2.51",
                       "1.03", "8 s", "one-frame", "input.heading", "±180", "HG_Facing",
                       "full suite", "known pre-existing", "prevLean", 'MovePose.EASE["turn"]',
                       "short way", "world-axis fallback", "735"):
            self.assertIn(needle, text)
        for prior in PRIORS:
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")
        for prior in PRIORS[1:]:
            self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", prior.read_text(encoding="utf-8"), re.M)),
                             f"{prior.name} must keep its 20 rounds")


if __name__ == "__main__":
    unittest.main()
