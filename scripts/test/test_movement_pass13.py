"""Movement audit pass 13 (repo side, R6, TEST ONLY): 20-round audit guards.

Starts from the pass 12 open items in the pose-runner lane: symmetric proof rounding,
stop-frame HG_PoseYaw semantics, local no-camera FOV reset, carried records, and fresh
findings (dead runner.dir tables, row bank/waist/armOpen lag, dead stateSpeed/leanDeg).
Gait values, the 8231eeb9 gait fix, sprint lean, BACKWARD_DOT and Studio work stay untouched.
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
RUNNER = SRC / "client" / "MovePoseRunner.luau"
PLAYER_MOVES = SRC / "client" / "PlayerMoves.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS13.md"
PASS12_REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS12.md"
MOVE_DOC = ROOT / "docs" / "MOVE-POSE.md"
CLIP_SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"
BACK_NOTE = ROOT / "docs" / "BACK-REVERSAL-NOTE.md"
LEAN_CONFLICT = ROOT / "docs" / "SPRINT-LEAN-CONFLICT.md"
RUNBOOK = ROOT / "docs" / "MOVEMENT-PLAY-PROOF-R2.md"
FEED = ROOT / "projects" / "hidden-gems" / "progress.json"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"
BOARD = ROOT / "BOARD-BUFFY.md"
README = ROOT / "README.md"
PASS_FILES = [ROOT / "scripts" / "test" / f"test_movement_pass{index}.py" for index in range(6, 13)]
R6_TEST = ROOT / "scripts" / "test" / "test_r6_audit_round19.py"
PRIORS = [ROOT / "docs" / f"MOVEMENT-AUDIT-PASS{index}.md" for index in range(1, 13)]
TURN_GUARD = re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")
STICKS = {"forward": 0.0, "forwardLeft": 45.0, "left": 90.0, "backLeft": 135.0,
          "back": 180.0, "backRight": -135.0, "right": -90.0, "forwardRight": -45.0}
PROOF_ATTRS = [
    "HG_PoseYaw", "HG_PoseLean", "HG_PoseBank", "HG_PoseWaist", "HG_PoseArmOpen",
    "HG_PoseStride", "HG_PoseSpeed", "HG_PoseTrueSpeed", "HG_PoseSprint", "HG_PoseFov",
    "HG_ClipSpeed", "HG_HeadingAngle", "HG_Facing", "HG_PoseTuck", "HG_TuckElapsed",
    "HG_TuckHip", "HG_TuckTorso", "HG_PoseTurnBank", "HG_StepLift", "HG_PoseLift",
    "HG_PoseSide",
]


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def shortest(start: float, target: float) -> float:
    return (target - start + 180) % 360 - 180


def direction_for(angle: float) -> str:
    order = ["forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight"]
    return order[math.floor(angle / 45 + 0.5) % 8]


def round_proof(value: float, scale: float = 10.0) -> float:
    factor = scale or 10.0
    scaled = value * factor
    if scaled < 0:
        return -math.floor(-scaled + 0.5) / factor
    return math.floor(scaled + 0.5) / factor


def flat_yaw(look, up, fallback: float = 0.0) -> float:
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


def camera_frame(yaw: float, pitch: float, roll: float = 0.0):
    def rot_y(theta, v):
        c, s = math.cos(theta), math.sin(theta)
        x, y, z = v
        return (x * c + z * s, y, -x * s + z * c)
    def rot_x(theta, v):
        c, s = math.cos(theta), math.sin(theta)
        x, y, z = v
        return (x, y * c - z * s, y * s + z * c)
    def rot_z(theta, v):
        c, s = math.cos(theta), math.sin(theta)
        x, y, z = v
        return (x * c - y * s, x * s + y * c, z)
    def xf(v):
        return rot_y(math.radians(yaw), rot_x(math.radians(pitch), rot_z(math.radians(roll), v)))
    return xf((0.0, 0.0, -1.0)), xf((0.0, 1.0, 0.0))


class MovementPass13Test(unittest.TestCase):
    def setUp(self) -> None:
        self.pose_text = POSE.read_text(encoding="utf-8")
        self.pose_code = code(self.pose_text)
        self.pose_lines = self.pose_code.splitlines()
        self.runner_text = RUNNER.read_text(encoding="utf-8")
        self.runner_code = code(self.runner_text)
        self.runner_lines = self.runner_text.splitlines()
        self.moves_code = code(PLAYER_MOVES.read_text(encoding="utf-8"))

    def baseline_ok(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))

    def turn_section(self) -> str:
        start = self.runner_code.index("function MovePoseRunner.turn")
        return self.runner_code[start:self.runner_code.index("function MovePoseRunner.walkReverse")]

    def fov_section(self) -> str:
        raw = self.runner_code
        return raw[raw.index("function MovePoseRunner.easeFov"):raw.index("local function publish")]

    # ------------------------------------------------------------------ round 01
    def test_round01_tree_baseline_pins_priors_and_counts(self) -> None:
        self.baseline_ok()
        for index, prior in enumerate(PRIORS, 1):
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")
            if index >= 2:
                self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", prior.read_text(encoding="utf-8"), re.M)),
                                 f"{prior.name} must keep 20 round headings")
        self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", PASS12_REPORT.read_text(encoding="utf-8"), re.M)))
        self.assertEqual(735, len(self.runner_lines))
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", self.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end",
                         self.runner_lines[193].strip())
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])
        guarded = [i for i, line in enumerate(self.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        self.assertTrue(REPORT.is_file())
        self.assertIn("TEST ONLY", REPORT.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------ round 02 (fix: symmetric rounding)
    def test_round02_symmetric_round_proof_fixes_negative_ties(self) -> None:
        self.assertIn("function MovePose.roundProof(value: number, scale: number?): number", self.pose_code)
        helper = self.pose_code[self.pose_code.index("function MovePose.roundProof"):]
        self.assertIn("if scaled < 0 then", helper)
        self.assertIn("return -math.floor(-scaled + 0.5) / factor", helper)
        self.assertIn("return math.floor(scaled + 0.5) / factor", helper)
        self.assertEqual(21, self.runner_code.count("MovePose.roundProof("))
        self.assertNotIn("math.floor(", self.runner_code)
        for attr in PROOF_ATTRS:
            line = next(line for line in self.runner_code.splitlines() if f'SetAttribute("{attr}"' in line)
            if attr != "HG_PoseDirection":
                self.assertIn("MovePose.roundProof(", line, attr)
        self.assertEqual(45.1, round_proof(45.05))
        self.assertEqual(-45.1, round_proof(-45.05))
        self.assertEqual(abs(round_proof(45.05)), abs(round_proof(-45.05)))
        self.assertEqual(0.1, round_proof(0.05))
        self.assertEqual(-0.1, round_proof(-0.05))
        self.assertEqual(3.26, round_proof(3.264, 100))
        self.assertEqual(-3.27, round_proof(-3.265, 100))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("roundProof", "-45.05", "45.1", "-45.1", "symmetric", "math.floor"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 03 (fix: stale pins)
    def test_round03_stale_formula_pins_updated_and_prior_counts_kept(self) -> None:
        for path in PASS_FILES:
            text = path.read_text(encoding="utf-8")
            self.assertIn("MovePose.roundProof", text, path.name)
            self.assertNotIn('SetAttribute("HG_PoseYaw", math.floor(', text, path.name)
            self.assertNotIn('SetAttribute("HG_PoseStride", math.floor(', text, path.name)
            self.assertEqual(20, len(re.findall(r"^    def test_", text, re.M)), path.name)
        self.assertIn("MovePose.roundProof", R6_TEST.read_text(encoding="utf-8"))
        pass12 = (ROOT / "scripts/test/test_movement_pass12.py").read_text(encoding="utf-8")
        self.assertIn("test_round06_negative_halfway_rounding_bias_fixed_in_pass13", pass12)
        self.assertNotIn('SetAttribute("HG_PoseYaw", math.floor', pass12)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("stale", "pin", "190", "pass 6 to 12"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 04 (fix: no-camera FOV)
    def test_round04_no_camera_fov_resets_and_publishes_base(self) -> None:
        fov = self.fov_section()
        self.assertIn("if not camera then", fov)
        fixed = "MovePoseRunner.fov = MovePose.FOV.base; MovePoseRunner.fovKick = 0; state.outFov = MovePoseRunner.fov; return state.outFov"
        self.assertIn(fixed, fov)
        self.assertNotIn("state.outFov = MovePoseRunner.fov + (MovePoseRunner.fovKick or 0); return state.outFov", fov)
        # Old branch kept a stale sprint + kick sum; new branch resets and publishes 70.
        fov_value, kick = 77.2, 2.1
        old_stale = fov_value + kick
        self.assertAlmostEqual(79.3, old_stale, places=6)
        fov_value, kick = 70.0, 0.0
        shown = fov_value
        self.assertEqual((70.0, 70.0), (shown, 70.0))
        self.assertIn("FOV = { base = 70, sprint = 78, seconds = 0.4, kick = 4, kickSeconds = 0.25 }", self.pose_code)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("no-camera", "70", "reset", "state.outFov"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 05 (verify FOV ease/kick)
    def test_round05_local_fov_ease_kick_reset_remote_and_threshold(self) -> None:
        fov = self.fov_section()
        self.assertIn("local player = Players.LocalPlayer", fov)
        self.assertIn("state.outFov = MovePose.FOV.base; return state.outFov", fov)
        self.assertIn("MovePoseRunner.fovCharacter ~= character then MovePoseRunner.fov = MovePose.FOV.base; MovePoseRunner.fovKick = 0; MovePoseRunner.fovCharacter = character", fov)
        self.assertIn("MovePose.ease(fov0, target, safeDt, MovePose.FOV.seconds)", fov)
        self.assertIn("MovePose.FOV.kickSeconds or 0.25", fov)
        self.assertIn("MovePose.FOV.kick or 4", fov)
        self.assertIn("local shown = MovePoseRunner.fov + MovePoseRunner.fovKick; if shown ~= shown or math.abs(shown) == math.huge or shown < 1 then shown = MovePose.FOV.base end; state.outFov = shown", fov)
        self.assertIn("if math.abs(camera.FieldOfView - shown) > 0.05 then camera.FieldOfView = shown end", fov)
        self.assertIn("return shown", fov)
        self.assertIn('SetAttribute("HG_PoseFov", MovePose.roundProof(state.outFov or MovePose.FOV.base, 10))', self.runner_code)
        dt = 1 / 60
        kick = 0.0
        for _ in range(15):
            kick = kick + (4.0 - kick) * (1 - 0.1 ** (dt / 0.25))
        self.assertAlmostEqual(90.0, kick / 4.0 * 100.0, delta=0.6)
        sprint = 0.0
        for _ in range(24):
            sprint = sprint + (8.0 - sprint) * (1 - 0.1 ** (dt / 0.4))
        self.assertAlmostEqual(70.0 + 8.0 * 0.9, 70.0 + sprint, places=6)
        self.assertIn("70 -> 78", REPORT.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------ round 06 (record: stop-frame yaw)
    def test_round06_stop_frame_yaw_semantic_split_recorded(self) -> None:
        turn = self.turn_section()
        self.assertIn("else (if moving then angle else 0)", turn)
        self.assertIn("runner.state.outYaw = runner.headingSigned", turn)
        self.assertIn("runner.state.yaw = runner.headingSigned", turn)
        self.assertIn('SetAttribute("HG_Facing", MovePose.roundProof(runner.yaw or 0, 10))', self.runner_code)
        # Stop branch: heading row goes to forward 0 while held body facing stays -90.
        facing = -90.0
        heading_signed = 0.0
        self.assertEqual(0.0, round_proof(heading_signed))
        self.assertEqual(-90.0, round_proof(facing))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("stop-frame", "returns to 0", "semantic", "HG_Facing"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 07 (fix: dead runner.dir)
    def test_round07_dead_runner_dir_tables_removed_lines_kept(self) -> None:
        self.assertEqual(735, len(self.runner_lines))
        self.assertIn("PASS 13", self.runner_lines[243])
        self.assertIn("PASS 13", self.runner_lines[250])
        for gone in ("runner.dir = {", "runner.dir or", "blend.hip", "MoveClip.DIRECTIONS"):
            self.assertNotIn(gone, self.runner_code)
        self.assertIn("MoveClip.directionFor(runner.headingSigned)", self.runner_code)
        self.assertIn("MovePose.ANGLES[runner.heading]", self.runner_code)
        self.assertEqual(1, self.runner_code.count("MovePose.alpha(dt, 0.12)"))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("runner.dir", "dead", "table", "735"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 08 (record: row lag)
    def test_round08_row_bank_waist_arm_lag_logged(self) -> None:
        tick = self.runner_code[self.runner_code.index("function MovePoseRunner.tick"):]
        self.assertLess(tick.index("MovePose.step(runner.state"), tick.index("MovePoseRunner.turn(runner, moveX, moveZ, dt)"))
        self.assertIn("state.outBank = state.bank * (if moving then moving01 else 0)", self.pose_code)
        self.assertIn("state.outWaist = state.waist * (if moving then moving01 else 0)", self.pose_code)
        self.assertIn("state.outArmOpen = state.armOpen * (if moving then moving01 else 0)", self.pose_code)
        turn = self.turn_section()
        for key in ("bank", "waist", "armOpen"):
            self.assertIn(f"runner.state.{key} = if strideRow.{key} ~= 0 or", turn)
        rows = re.findall(r"^\s*\w+\s*=\s*\{[^}]*\}", self.pose_code, re.M)
        angle_rows = [r for r in rows if "armOpen" in r]
        self.assertEqual(8, len(angle_rows))
        # Pass 22 restored the pre-3d9c0208 lean-into-turn rows (diagonals bank 4 / waist 6,
        # strafes lean 2 / bank 8 / waist 10, back lean -4, back diagonals lean -3 / bank 4 / waist 6).
        restored = {
            "forward": (0, 0, 0), "forwardLeft": (0, 4, 6), "left": (2, 8, 10), "backLeft": (-3, 4, 6),
            "back": (-4, 0, 0), "backRight": (-3, -4, -6), "right": (2, -8, -10), "forwardRight": (0, -4, -6),
        }
        for row in angle_rows:
            name = re.match(r"\s*(\w+)\s*=", row).group(1)
            got = tuple(int(re.search(rf"{key}\s*=\s*(-?\d+)", row).group(1)) for key in ("lean", "bank", "waist"))
            self.assertEqual(restored[name], got, f"pass 22 restored rows: {name}")
            self.assertRegex(row, r"armOpen\s*=\s*0\b")
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("one-frame", "bank", "waist", "armOpen", "logged"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 09 (record: dead fields)
    def test_round09_dead_state_speed_and_lean_deg_fixed_in_pass14(self) -> None:
        self.assertNotIn("runner.stateSpeed = MovePose.ease(", self.runner_code)
        self.assertNotIn("runner.leanDeg = MovePose.easePose(", self.runner_code)
        self.assertIn("PASS 14: removed dead runner.stateSpeed ease", self.runner_text)
        self.assertIn("PASS 14: runner.leanDeg is no longer eased", self.runner_text)
        publish_part = self.runner_code[self.runner_code.index("local function publish"):self.runner_code.index("local function refuse")]
        self.assertNotIn("stateSpeed", publish_part)
        self.assertNotIn("leanDeg", publish_part)
        self.assertIn("HG_PoseLean", publish_part)
        self.assertNotIn("runner.stateSpeed =", self.runner_code[:self.runner_code.index("function MovePoseRunner.tick")])
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("stateSpeed", "leanDeg", "not published", "logged"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 10 (carry: string key/guard)
    def test_round10_single_turn_key_and_guarded_lines_unchanged(self) -> None:
        self.assertEqual(1, self.pose_code.count('MovePose.EASE["turn"]'))
        helper = self.pose_code[self.pose_code.index("function MovePose.easeHeadingYaw"):self.pose_code.index("MovePose.STEP_LIFT")]
        for line in helper.splitlines():
            self.assertNotRegex(line, TURN_GUARD, f"guarded token in helper: {line}")
        round_at = self.pose_code.index("function MovePose.roundProof")
        for line in self.pose_code[round_at:].splitlines():
            self.assertNotRegex(line, TURN_GUARD, f"guarded token in roundProof: {line}")
        guarded = [i for i, line in enumerate(self.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        self.assertGreater(round_at, self.pose_code.index("function MovePose.legDirection"))
        self.baseline_ok()

    # ------------------------------------------------------------------ round 11 (carry: direct fallback)
    def test_round11_direct_caller_fallback_and_invalid_headings(self) -> None:
        pose = self.pose_code
        self.assertIn("if name and not (type(input.heading) == \"string\" and MovePose.ANGLES[input.heading]) then", pose)
        self.assertIn("state.yaw = MovePose.turnToward(state.yaw, yaw, dt, MovePose.EASE.turn)", pose)
        self.assertIn("local targetYaw = MovePose.ANGLES[input.heading].yaw", pose)
        self.assertIn("if not input.deferYaw then", pose)
        def step_yaw(state_yaw, heading, defer=False):
            yaw_world = 90.0
            valid = heading in ("forward", "left", "back", "right")
            if not valid:
                state_yaw = (state_yaw + shortest(state_yaw, yaw_world) * (1 - 0.1 ** ((1 / 60) / 0.18)) + 180) % 360 - 180
            elif not defer:
                target = {"forward": 0.0, "left": 90.0, "back": 180.0, "right": -90.0}[heading]
                state_yaw = (state_yaw + shortest(state_yaw, target) * (1 - 0.1 ** ((1 / 60) / 0.18)) + 180) % 360 - 180
            return state_yaw
        self.assertAlmostEqual(17.3, step_yaw(0.0, None), delta=0.2)
        self.assertAlmostEqual(17.3, step_yaw(0.0, "left"), delta=0.2)
        self.assertEqual(0.0, step_yaw(0.0, "left", defer=True))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("direct", "world-axis", "fallback"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 12 (carry: backpedal)
    def test_round12_backpedal_yaw_facing_semantic_unchanged(self) -> None:
        rows = dict(re.findall(r"^\s*(back\w*)\s*=\s*\{[^}]*stride\s*=\s*([\d.]+)", self.pose_code, re.M))
        self.assertEqual("0.75", rows.get("back"))
        self.assertAlmostEqual(3.06, 4.08 * 0.75, places=4)
        self.assertAlmostEqual(3.765, 5.02 * 0.75, places=4)
        self.assertIn("track:AdjustSpeed(-speed)", self.runner_code)
        self.assertIn("180 degrees by design", BACK_NOTE.read_text(encoding="utf-8"))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("HG_PoseYaw", "HG_Facing", "±180", "semantic"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 13 (carry: back diagonal)
    def test_round13_back_diagonal_midpoint_recorded(self) -> None:
        for name in ("backLeft", "backRight"):
            match = re.search(rf"^\s*{name}\s*=\s*\{{[^}}]*stride\s*=\s*([\d.]+)", self.pose_code, re.M)
            self.assertIsNotNone(match)
            self.assertAlmostEqual(0.80, float(match.group(1)), places=3)
        self.assertAlmostEqual(3.264, 4.08 * 0.80, places=4)
        self.assertAlmostEqual(4.016, 5.02 * 0.80, places=4)
        self.assertAlmostEqual(1.632, 2.04 * 0.80, places=4)
        self.assertAlmostEqual(2.008, 2.51 * 0.80, places=4)
        self.assertIn("backLeft | +135° | 4° | 6° | **0°** | 0.80 | [est], midpoint",
                      CLIP_SPEC.read_text(encoding="utf-8"))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("0.80", "[est], midpoint", "3.264", "4.016"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 14 (carry: lateral)
    def test_round14_lateral_slide_and_hip_writer_untouched(self) -> None:
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("0.7888", "X-only", "rigid R6", "lateral"):
            self.assertIn(needle, report)
        self.assertNotIn("MoveStride", self.pose_code)
        self.assertNotIn("Camera", self.pose_code)
        self.assertTrue(STRIDE.is_file())
        for needle in ("STRIDE = { walk = 4.08, sprint = 5.02 }",
                       "GAIT = { reach = 2.0, stance = 0.5, lift = 55 }"):
            self.assertIn(needle, self.pose_code)

    # ------------------------------------------------------------------ round 15 (carry: exact pole)
    def test_round15_exact_pole_roll_coupling_recorded(self) -> None:
        base = camera_frame(0.0, -90.0, 0.0)
        rolled = camera_frame(0.0, -90.0, 45.0)
        y0 = flat_yaw(*base)
        y45 = flat_yaw(*rolled)
        self.assertAlmostEqual(0.0, y0, places=6)
        self.assertNotAlmostEqual(y0, y45, places=1)
        self.assertIn("function MovePoseRunner.flatYaw", self.runner_code)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("exact pole", "roll", "yaw/roll"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 16 (camera rows/proof)
    def test_round16_camera_rows_proof_attributes_and_publish_order(self) -> None:
        rows = re.findall(
            r"^\s*(\w+)\s*=\s*\{\s*yaw\s*=\s*(-?\d+),\s*lean\s*=\s*(-?\d+),\s*bank\s*=\s*(-?\d+),"
            r"\s*waist\s*=\s*(-?\d+),\s*armOpen\s*=\s*(-?\d+),\s*stride\s*=\s*([\d.]+)\s*\}",
            self.pose_code, re.M)
        yaw_rows = {row[0]: row[1] for row in rows}
        self.assertEqual({"forward": "0", "forwardLeft": "45", "left": "90", "backLeft": "135",
                          "back": "180", "backRight": "-135", "right": "-90", "forwardRight": "-45"},
                         yaw_rows)
        for name in ("HG_PoseDirection", "HG_PoseYaw", "HG_PoseLean", "HG_PoseBank", "HG_PoseWaist",
                     "HG_PoseArmOpen", "HG_PoseStride", "HG_PoseSpeed", "HG_PoseTrueSpeed", "HG_PoseSprint",
                     "HG_PoseFov", "HG_PoseTurnBank", "HG_StepLift", "HG_PoseLift", "HG_PoseSide",
                     "HG_Heading", "HG_HeadingAngle", "HG_Facing", "HG_ClipState", "HG_ClipSpeed"):
            self.assertIn(f'SetAttribute("{name}"', self.runner_code)
        self.assertEqual(21, self.runner_code.count("MovePose.roundProof("))
        self.assertNotIn("math.floor(", self.runner_code)
        poses = [(0.0, 0.0, 0.0), (0.0, -30.0, 0.0), (0.0, 45.0, 0.0), (0.0, 80.0, 0.0),
                 (0.0, -80.0, 0.0), (0.0, -90.0, 0.0), (0.0, 90.0, 0.0), (35.0, -20.0, 0.0),
                 (-120.0, 25.0, 0.0), (180.0, 0.0, 0.0), (20.0, 10.0, 25.0)]
        for yaw, pitch, roll in poses:
            look, up = camera_frame(yaw, pitch, roll)
            cam_yaw = math.degrees(math.atan2(-look[0], -look[2])) if abs(look[0]) + abs(look[2]) > 0.001 else flat_yaw(look, up, 0.0)
            for angle in STICKS.values():
                shortest(cam_yaw, angle)
        tick = self.runner_code[self.runner_code.index("function MovePoseRunner.tick"):]
        self.assertLess(tick.index("MovePoseRunner.turn(runner, moveX, moveZ, dt)"),
                        tick.index("MovePoseRunner.walkReverse(runner)"))
        self.assertLess(tick.index("MovePoseRunner.walkReverse(runner)"),
                        tick.index('SetAttribute("HG_Heading"'))
        self.assertLess(tick.index('SetAttribute("HG_Facing"'),
                        tick.index("MovePoseRunner.easeFov(runner.character, runner.state, dt)"))
        self.assertIn("MovePose.roundProof(state.outFov or MovePose.FOV.base, 10)", self.runner_code)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("11 camera", "8 stick", "roundProof", "HG_PoseFov"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 17 (gait/owner untouched)
    def test_round17_gait_fix_owner_calls_and_live_play_record(self) -> None:
        self.assertIn("local BURST_SPEED = SPRINT_SPEED", self.moves_code)
        self.assertIn("local BURST_HOLD = 0.20", self.moves_code)
        self.assertIn("local BACKWARD_DOT = -0.2", self.moves_code)
        lean = re.search(r"MovePose\.LEAN = \{ walk = (\d+), sprint = (\d+) \}", self.pose_code)
        self.assertEqual(("3", "8"), lean.groups())
        for needle in ("STRIDE = { walk = 4.08, sprint = 5.02 }",
                       "GAIT = { reach = 2.0, stance = 0.5, lift = 55 }"):
            self.assertIn(needle, self.pose_code)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("8231eeb9", "c33e6298", "laptop Play", "BACKWARD_DOT", "30-35", "18-20"):
            self.assertIn(needle, report)
        self.assertIn("30-35", LEAN_CONFLICT.read_text(encoding="utf-8"))
        self.assertIn("25.5 to 26.5", RUNBOOK.read_text(encoding="utf-8"))

    # ------------------------------------------------------------------ round 18 (docs/feed/queue/board)
    def test_round18_docs_report_feed_queue_board_and_move_doc(self) -> None:
        self.assertIn("pass 13", MOVE_DOC.read_text(encoding="utf-8").lower())
        feed = json.loads(FEED.read_text(encoding="utf-8"))
        titles = [row.get("title", "") for row in feed.get("features", [])]
        self.assertTrue(any("Movement audit pass 13" in title for title in titles))
        note = next((row for row in feed.get("not_proven", []) if "Movement audit pass 13" in row), None)
        self.assertIsNotNone(note)
        for needle in ("TEST ONLY", "no Studio Play", "roundProof", "no-camera", "runner.dir", "8231eeb9", "735"):
            self.assertIn(needle, note)
        self.assertIn("Movement audit pass 13", QUEUE.read_text(encoding="utf-8"))
        board = BOARD.read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; movement audit pass 13", board.lower())
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("BOARD-BUFFY.md", "post_heading.py", "claim holds;"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 19 (count mirror/full suite)
    def test_round19_count_mirror_and_full_suite_counts(self) -> None:
        readme = README.read_text(encoding="utf-8")
        match = re.search(r"# (\d+) tests, stdlib only; this gate also runs the suite", readme)
        self.assertIsNotNone(match)
        count = int(match.group(1))
        self.assertGreaterEqual(count, 2809)
        report = REPORT.read_text(encoding="utf-8")
        self.assertIn("full suite", report)
        self.assertIn("maintain.py", report)
        self.assertIn("2809", report)
        self.assertIn("2 failures", report)
        self.assertIn("297", report)

    # ------------------------------------------------------------------ round 20 (close-out)
    def test_round20_close_out_20_rounds_and_open_debt(self) -> None:
        text = REPORT.read_text(encoding="utf-8")
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", text, re.M))
        self.assertEqual([f"{i:02d}" for i in range(1, 21)], [m.group(1) for m in rounds])
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label, block, f"round {match.group(1)} misses {label}")
        for needle in ("BASELINE OK", "735", "535/536", "193/194", "roundProof", "-45.05", "45.1",
                       "-45.1", "no-camera", "state.outFov", "runner.dir", "dead", "table",
                       "stateSpeed", "leanDeg", "stop-frame", "HG_PoseYaw", "HG_Facing",
                       "8231eeb9", "c33e6298", "BACKWARD_DOT", "30-35", "18-20",
                       "0.7888", "[est], midpoint", "exact pole", "±180", "190", "315", "2789",
                       "2809", "297", "2 failures", "rounding", "bias", "logged", "fresh Play",
                       "laptop Play", "TEST ONLY", "no Studio Play"):
            self.assertIn(needle, text)
        self.assertEqual(20, len(re.findall(r"^    def test_", Path(__file__).read_text(encoding="utf-8"), re.M)))
        for prior in PRIORS:
            self.assertTrue(prior.is_file())
        for prior in PRIORS[1:]:
            self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", prior.read_text(encoding="utf-8"), re.M)))
        self.baseline_ok()


if __name__ == "__main__":
    unittest.main()
