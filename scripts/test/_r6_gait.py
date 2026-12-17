"""Shared R6 joint-solve model for the movement Play-proof tests (TEST ONLY).

Reads the real R6 hip Motor6D C0/C1 and leg size from StarterCharacter.rbxmx and re-applies the
MoveStride/MovePose gait maths as written in the source, so a planted-share or separation test
checks the rendered sole of a real joint solve: Part1 = Part0 * C0 * Transform * C1^-1.
"""

from __future__ import annotations

import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
POSE = SRC / "shared" / "MovePose.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
STARTER = SRC / "world" / "StarterCharacter.rbxmx"

ANGLE_ROW = re.compile(
    r"^\s*(\w+)\s*=\s*\{\s*yaw\s*=\s*(-?\d+),\s*lean\s*=\s*(-?\d+),\s*bank\s*=\s*(-?\d+),"
    r"\s*waist\s*=\s*(-?\d+),\s*armOpen\s*=\s*(-?\d+),\s*stride\s*=\s*([\d.]+)\s*\}",
    re.MULTILINE,
)
IDENT = [[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]]


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def mat_mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def mat_vec(a, v):
    return [sum(a[i][k] * v[k] for k in range(3)) for i in range(3)]


def mat_t(a):
    return [[a[j][i] for j in range(3)] for i in range(3)]


def dot(a, b) -> float:
    return sum(x * y for x, y in zip(a, b))


def sub(a, b):
    return [x - y for x, y in zip(a, b)]


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def frame(rotation, position):
    return (rotation, [float(position[0]), float(position[1]), float(position[2])])


def frame_mul(f1, f2):
    r1, t1 = f1
    r2, t2 = f2
    return (mat_mul(r1, r2), add(t1, mat_vec(r1, t2)))


def frame_inv(f):
    r, t = f
    rt = mat_t(r)
    neg = mat_vec(rt, t)
    return (rt, [-neg[0], -neg[1], -neg[2]])


def frame_point(f, p):
    r, t = f
    return add(mat_vec(r, p), t)


def rot_axis(axis, angle: float):
    length = math.sqrt(dot(axis, axis))
    if length <= 1e-12:
        return [row[:] for row in IDENT]
    x, y, z = [value / length for value in axis]
    c, s = math.cos(angle), math.sin(angle)
    t = 1.0 - c
    return [
        [t * x * x + c, t * x * y - s * z, t * x * z + s * y],
        [t * x * y + s * z, t * y * y + c, t * y * z - s * x],
        [t * x * z - s * y, t * y * z + s * x, t * z * z + c],
    ]


def rot_x(angle: float):
    c, s = math.cos(angle), math.sin(angle)
    return [[1.0, 0.0, 0.0], [0.0, c, -s], [0.0, s, c]]


def parse_rbxmx_cframes(text: str) -> dict[str, tuple]:
    found = {}
    for side, name in (("left", "Left Hip"), ("right", "Right Hip")):
        block = re.search(
            r'<string name="Name">' + name + r"</string>(.*?)</Item>",
            text,
            re.DOTALL,
        )
        if not block:
            raise AssertionError(f"StarterCharacter.rbxmx has no {name}")
        frames = {}
        for cname in ("C0", "C1"):
            cf = re.search(
                r'<CoordinateFrame name="' + cname + r'">(.*?)</CoordinateFrame>',
                block.group(1),
                re.DOTALL,
            )
            if not cf:
                raise AssertionError(f"{name} has no {cname}")
            values = {tag: float(value) for tag, value in re.findall(r"<([XYZR]\d*)>([-\d.]+)</\1>", cf.group(1))}

            def r(row: int, col: int) -> float:
                return values[f"R{row}{col}"]

            rotation = [[r(0, 0), r(0, 1), r(0, 2)], [r(1, 0), r(1, 1), r(1, 2)], [r(2, 0), r(2, 1), r(2, 2)]]
            frames[cname] = frame(rotation, [values["X"], values["Y"], values["Z"]])
        found[side] = frames
    return found


def parse_leg_size(text: str) -> list[float]:
    block = re.search(r'<string name="Name">Left Leg</string>.*?<Vector3 name="size">(.*?)</Vector3>', text, re.DOTALL)
    if not block:
        raise AssertionError("StarterCharacter.rbxmx has no Left Leg size")
    values = {tag: float(value) for tag, value in re.findall(r"<([XYZ])>([\d.]+)</\1>", block.group(1))}
    return [values["X"], values["Y"], values["Z"]]


class PoseModel:
    """The MovePose numbers and gait helpers as written in Shared/MovePose.luau."""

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
        self.axis_ease = self.scalar("AXIS_EASE")
        self.max_swing = self.scalar("MAX_SWING_ANGLE")
        self.rows = {name: float(stride) for name, *_rest, stride in ANGLE_ROW.findall(self.code)}
        fallback = re.search(r'MovePose\.DIRECTION_STRIDE_FALLBACK = "(\w+)"', self.code)
        if not fallback:
            raise AssertionError("MovePose.DIRECTION_STRIDE_FALLBACK is missing")
        self.fallback = fallback.group(1)

    def scalar(self, name: str) -> float:
        found = re.search(rf"MovePose\.{name} = ([\d.]+)", self.code)
        if not found:
            raise AssertionError(f"MovePose.{name} is missing")
        return float(found.group(1))

    def table_value(self, table: str, key: str) -> float:
        found = re.search(rf"MovePose\.{table} = \{{[^}}]*\b{key} = (-?[\d.]+)", self.code, re.DOTALL)
        if not found:
            raise AssertionError(f"MovePose.{table}.{key} is missing")
        return float(found.group(1))

    def stride_for(self, speed: float, direction: str | None = None) -> float:
        if speed <= self.walk:
            base = self.stride_walk
        elif speed >= self.sprint:
            base = self.stride_sprint
        else:
            k = (speed - self.walk) / (self.sprint - self.walk)
            base = self.stride_walk + (self.stride_sprint - self.stride_walk) * (k * k * (3 - 2 * k))
        name = direction if isinstance(direction, str) and direction in self.rows else self.fallback
        return base * self.rows[name]

    def gear_speed(self, speed: float) -> float:
        """Gait R3: the gear-locked speed used for stride, phase, foot offsets and separation."""
        found = re.search(r"MovePose\.STRIDE_GEAR = ([\d.]+)", self.code)
        if not found or "function MovePose.gearSpeed(" not in self.code:
            raise AssertionError("MovePose has no gear-locked stride helper (STRIDE_GEAR / gearSpeed)")
        split = float(found.group(1))
        return self.sprint if speed >= split else self.walk

    def ease_seconds(self, key: str) -> float:
        found = re.search(rf"MovePose\.EASE\s*=.*?\b{key}\s*=\s*([\d.]+)", self.code, re.DOTALL)
        if not found:
            raise AssertionError(f"MovePose.EASE.{key} is missing")
        return float(found.group(1))

    def cycle_distance(self, speed: float, direction: str | None = None) -> float:
        return self.stride_for(speed, direction)

    def hip_for(self, offset: float) -> float:
        k = max(-1.0, min(1.0, offset / self.reach))
        return math.degrees(math.asin(k))

    def foot_at(self, q: float, speed: float, direction: str | None = None):
        stride = self.stride_for(speed, direction)
        p = q % 1.0
        sweep = stride * 0.5
        half = sweep * 0.5
        if p < self.stance:
            k = p / self.stance
            return half - sweep * k, 0.0
        k = (p - self.stance) / (1.0 - self.stance)
        smooth = k * k * (3.0 - 2.0 * k)
        return -half + sweep * smooth, math.sin(math.pi * k)

    def separation_for(self, speed: float, direction: str | None = None) -> float:
        ahead, _ = self.foot_at(0.0, speed, direction)
        behind, _ = self.foot_at(self.stance, speed, direction)
        return ahead - behind

    def alpha(self, dt: float, seconds: float) -> float:
        if dt <= 0:
            return 0.0
        if seconds <= 0:
            return 1.0
        return 1.0 - 0.1 ** (dt / seconds)

    def travel_axis(self, along: float, lateral: float) -> tuple[float, float]:
        f, r = along, lateral
        if f < 0:
            f, r = -f, -r
        mag = math.sqrt(f * f + r * r)
        if mag <= 1e-6:
            return 0.0, 1.0
        return r / mag, f / mag

    def axis_step(self, right: float, forward: float, target_right: float, target_forward: float, dt: float):
        a = self.alpha(dt, self.axis_ease)
        r = right + (target_right - right) * a
        f = forward + (target_forward - forward) * a
        mag = math.sqrt(r * r + f * f)
        if mag <= 1e-6:
            return 0.0, 1.0
        return r / mag, f / mag

    @staticmethod
    def lock_distance(along: float, magnitude: float) -> float:
        return -abs(magnitude) if along < 0 else abs(magnitude)

    def gait_phase(self, phase: float, distance: float, speed: float, direction: str | None = None) -> float:
        cycle = self.cycle_distance(speed, direction)
        if cycle <= 0:
            return phase % 1.0
        return (phase + distance / cycle) % 1.0

    def leg_direction(self, offset: float, lifted: float, axis_right: float, axis_forward: float):
        degrees = self.hip_for(offset) + self.lift * lifted
        degrees = max(-self.max_swing, min(self.max_swing, degrees))
        angle = math.radians(degrees)
        sin_a = math.sin(angle)
        return [sin_a * axis_right, -math.cos(angle), -sin_a * axis_forward]


class R6Hips:
    """The real R6 hip joints from StarterCharacter.rbxmx, posed by the MoveStride write."""

    def __init__(self, model: PoseModel) -> None:
        self.model = model
        text = STARTER.read_text(encoding="utf-8")
        self.cframes = parse_rbxmx_cframes(text)
        self.leg_size = parse_leg_size(text)
        self.leg_half = self.leg_size[1] * 0.5
        self.base = {}
        self.c1_inv = {}
        self.anchors = {}
        for side in ("left", "right"):
            c0 = self.cframes[side]["C0"]
            c1 = self.cframes[side]["C1"]
            base = frame_mul(c0, frame_inv(c1))
            self.base[side] = base
            self.c1_inv[side] = frame_inv(c1)
            center = base[1]
            self.anchors[side] = [center[0], center[1] + self.leg_half, center[2]]

    def rest_sole_y(self) -> float:
        return frame_point(self.base["left"], [0.0, -self.leg_half, 0.0])[1]

    def sole(self, side: str, offset: float, lifted: float, axis_right: float, axis_forward: float,
             clip: float | None = None):
        anchor = self.anchors[side]
        along = anchor[0] * axis_right - anchor[2] * axis_forward
        direction = self.model.leg_direction(offset - along, lifted, axis_right, axis_forward)
        down = [0.0, -1.0, 0.0]
        axis = cross(down, direction)
        dot_down = max(-1.0, min(1.0, dot(down, direction)))
        if math.sqrt(dot(axis, axis)) < 1e-6:
            swing = [[1.0, 0.0, 0.0], [0.0, -1.0, 0.0], [0.0, 0.0, -1.0]] if dot_down < 0 else [r[:] for r in IDENT]
        else:
            swing = rot_axis(axis, math.acos(dot_down))
        c0 = frame_mul(frame_mul(frame(swing, anchor), frame(IDENT, [-anchor[0], -anchor[1], -anchor[2]])),
                       self.cframes[side]["C0"])
        if clip is not None:
            # The stock clip's hip pitch is a rotation about the torso X axis. Roblox applies
            # Motor6D.Transform in the joint C0 frame, so convert the torso-frame Rx(clip) into
            # that frame: Transform = C0^-1 * Rx(clip) * C0.
            c0_rot = c0[0]
            torso_rot = rot_x(math.radians(clip))
            local_rot = mat_mul(mat_mul(mat_t(c0_rot), torso_rot), c0_rot)
            c0 = frame_mul(c0, frame(local_rot, [0.0, 0.0, 0.0]))
        part1 = frame_mul(c0, self.c1_inv[side])
        return frame_point(part1, [0.0, -self.leg_half, 0.0])

    def sole_torso(self, side: str, offset: float, lifted: float, axis_right: float,
                   axis_forward: float, pitch_deg: float = 0.0, bob: float = 0.0,
                   compensated: bool = False):
        """Rendered sole when the stock RootJoint clip pitches/rolls the torso.

        Old writer (compensated=False): the hip C0 is written in the torso frame, so the
        RootJoint pitch rotates both the hip anchor and the leg direction. Gait R3 writer
        (compensated=True): hip C0 is written in PreSimulation in the root frame with the
        anchor restored to the rest root anchor, so the torso clip lean no longer moves
        the legs.
        """
        anchor = self.anchors[side]
        along = anchor[0] * axis_right - anchor[2] * axis_forward
        direction = self.model.leg_direction(offset - along, lifted, axis_right, axis_forward)
        length = self.leg_half * 2.0
        if compensated:
            return [anchor[i] + length * direction[i] for i in range(3)]
        rotation = rot_x(math.radians(-pitch_deg))
        anchor_root = mat_vec(rotation, anchor)
        anchor_root = [anchor_root[0], anchor_root[1] + bob, anchor_root[2]]
        direction_root = mat_vec(rotation, direction)
        return [anchor_root[i] + length * direction_root[i] for i in range(3)]


def travel_components(model: PoseModel, direction: str) -> tuple[float, float]:
    """Unit travel components (forward, right) in the body frame for a driven direction row."""
    if direction in ("forward", "forwardLeft", "forwardRight"):
        return 1.0, 0.0
    if direction == "back":
        return -1.0, 0.0
    if direction == "backLeft":
        return -0.6147, -0.7888
    if direction == "backRight":
        return -0.6147, 0.7888
    raise AssertionError("strafe rows keep the stock clip: " + direction)


def contact_separation(rig: R6Hips, model: PoseModel, direction: str, speed: float,
                        axis: tuple[float, float] | None = None, clip: bool = False) -> float:
    """Front-to-back sole distance at contact, projected on the travel direction."""
    along, lateral = travel_components(model, direction)
    travel_vec = [lateral, 0.0, -along]
    axis_right, axis_forward = axis if axis is not None else model.travel_axis(along, lateral)
    lh_offset, lh_lift = model.foot_at(0.0, speed, direction)
    rh_offset, rh_lift = model.foot_at(model.stance, speed, direction)
    lh = rig.sole("left", lh_offset, lh_lift, axis_right, axis_forward,
                  clip=(model.hip_for(lh_offset) + model.lift * lh_lift) if clip else None)
    rh = rig.sole("right", rh_offset, rh_lift, axis_right, axis_forward,
                  clip=(model.hip_for(rh_offset) + model.lift * rh_lift) if clip else None)
    return abs(dot(sub(lh, rh), travel_vec))


def gait_run(rig: R6Hips, model: PoseModel, direction: str, speed: float, *, seconds: float = 4.0,
             dt: float = 1.0 / 60.0, pinned: bool = True, clip: bool = False,
             axis_ease: bool = True, one_axis: bool = False, start_axis: tuple[float, float] | None = None,
             phase_in: float = 0.0):
    """Simulate steady ground travel and measure the rendered soles from the real joint solve."""
    along, lateral = travel_components(model, direction)
    travel_vec = [lateral, 0.0, -along]  # torso frame: x right, forward -z
    perpendicular = [-travel_vec[2], 0.0, travel_vec[0]]
    target_right, target_forward = model.travel_axis(along, lateral)
    axis_right, axis_forward = start_axis if start_axis is not None else (0.0, 1.0)
    phase = phase_in
    body = [0.0, 0.0, 0.0]
    frames = int(round(seconds / dt))
    stance_frames = 0
    planted = 0
    worst_drift = 0.0
    worst_lateral = 0.0
    run_start = {"left": None, "right": None}
    previous = {"left": None, "right": None}
    max_sole_rise = -1e9
    rest_y = rig.rest_sole_y()
    for _ in range(frames):
        step = speed * dt
        if axis_ease:
            axis_right, axis_forward = model.axis_step(axis_right, axis_forward, target_right, target_forward, dt)
        else:
            axis_right, axis_forward = target_right, target_forward
        if one_axis:
            axis_right, axis_forward = 0.0, 1.0
        progress = model.lock_distance(along * step, step)
        phase = model.gait_phase(phase, progress, speed, direction)
        body = add(body, [value * step for value in travel_vec])
        for side, q in (("left", phase), ("right", (phase + 0.5) % 1.0)):
            offset, lift = model.foot_at(q, speed, direction)
            clip_angle = None
            if clip and not pinned:
                clip_angle = model.hip_for(offset) + model.lift * lift
            sole = rig.sole(side, offset, lift, axis_right, axis_forward, clip=clip_angle)
            world = add(body, sole)
            rise = world[1] - rest_y
            if lift > 0.0:
                max_sole_rise = max(max_sole_rise, rise)
            if lift == 0.0:
                stance_frames += 1
                if previous[side] is None:
                    planted += 1
                    run_start[side] = world
                else:
                    delta = sub(world, previous[side])
                    horizontal = [delta[0], 0.0, delta[2]]
                    drift = math.sqrt(dot(horizontal, horizontal)) / step
                    worst_drift = max(worst_drift, drift)
                    lateral = abs(dot(sub(world, run_start[side]), perpendicular))
                    worst_lateral = max(worst_lateral, lateral)
                    if drift <= 0.02:
                        planted += 1
                previous[side] = world
            else:
                previous[side] = None
                run_start[side] = None
    return {
        "share": planted / max(stance_frames, 1),
        "worst_drift": worst_drift,
        "worst_lateral_studs": worst_lateral,
        "stance_frames": stance_frames,
        "separation": contact_separation(rig, model, direction, speed,
                                          axis=(0.0, 1.0) if one_axis else None),
        "control_separation": contact_separation(rig, model, direction, speed, clip=(clip and not pinned)),
        "sole_peak": max_sole_rise,
        "phase": phase,
        "axis": (axis_right, axis_forward),
    }


def planted_controls(rig: R6Hips, model: PoseModel, direction: str, speed: float, dt: float = 1.0 / 60.0):
    """Return (pinned metrics, old unpinned clip metrics, old one-axis metrics) for a row."""
    pinned = gait_run(rig, model, direction, speed, dt=dt, pinned=True, clip=False, axis_ease=False)
    unpinned = gait_run(rig, model, direction, speed, dt=dt, pinned=False, clip=True, axis_ease=False)
    one_axis = gait_run(rig, model, direction, speed, dt=dt, pinned=True, clip=False, axis_ease=False, one_axis=True)
    return pinned, unpinned, one_axis
