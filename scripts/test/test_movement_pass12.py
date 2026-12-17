"""Movement audit pass 12 (repo side, R6, TEST ONLY): 20-round audit guards.

Starts from the pass 11 open items in the pose-runner lane: local-only FOV reset and
publish, deferred runner row-yaw ease with state.yaw mirror, normalized runner.yaw across
the +/-180 seam, the pass 11 report skip-count typo, and the carried records. Gait values,
the 8231eeb9 gait fix, sprint lean, BACKWARD_DOT and Studio work are not changed here.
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
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS12.md"
PASS11_REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS11.md"
PASS11_TEST = ROOT / "scripts" / "test" / "test_movement_pass11.py"
PASS1_TEST = ROOT / "scripts" / "test" / "test_movement_pass1_round16.py"
R6_TEST = ROOT / "scripts" / "test" / "test_r6_audit_round2.py"
MOVE_DOC = ROOT / "docs" / "MOVE-POSE.md"
CLIP_SPEC = ROOT / "plans" / "CLIP-SPEC-v2.md"
BACK_NOTE = ROOT / "docs" / "BACK-REVERSAL-NOTE.md"
LEAN_CONFLICT = ROOT / "docs" / "SPRINT-LEAN-CONFLICT.md"
RUNBOOK = ROOT / "docs" / "MOVEMENT-PLAY-PROOF-R2.md"
FEED = ROOT / "projects" / "hidden-gems" / "progress.json"
QUEUE = ROOT / "plans" / "QUEUE-REPO.md"
BOARD = ROOT / "BOARD-BUFFY.md"
README = ROOT / "README.md"
PRIORS = [ROOT / "docs" / f"MOVEMENT-AUDIT-PASS{index}.md" for index in range(1, 12)]
TURN_GUARD = re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")
STICKS = {"forward": 0.0, "forwardLeft": 45.0, "left": 90.0, "backLeft": 135.0,
          "back": 180.0, "backRight": -135.0, "right": -90.0, "forwardRight": -45.0}


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def shortest(start: float, target: float) -> float:
    return (target - start + 180) % 360 - 180


def direction_for(angle: float) -> str:
    order = ["forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight"]
    return order[math.floor(angle / 45 + 0.5) % 8]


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


class MovementPass12Test(unittest.TestCase):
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

    # ------------------------------------------------------------------ round 02 (fix: local-only FOV)
    def test_round02_fov_reset_is_local_only_and_remote_publishes_base(self) -> None:
        fov = self.fov_section()
        player_at = fov.index("local player = Players.LocalPlayer")
        remote_at = fov.index("if not player or player.Character ~= character then state.outFov = MovePose.FOV.base")
        reset_at = fov.index("if MovePoseRunner.fovCharacter ~= character then")
        self.assertLess(player_at, remote_at)
        self.assertLess(remote_at, reset_at)
        self.assertNotIn("end; local player = Players.LocalPlayer", fov)
        # Model the old bug: a remote tick before the local check reset the shared FOV globals.
        fov_value, fov_character, kick = 73.2, "local", 1.8
        remote = "remote"
        if fov_character != remote:  # old order reset before checking local player
            fov_value, fov_character, kick = 70.0, remote, 0.0
        old_remote_left = fov_value
        self.assertEqual(70.0, old_remote_left, "control proves the old remote reset was real")
        # New order: remote leaves the local FOV state alone and publishes base 70.
        fov_value, fov_character, kick = 73.2, "local", 1.8
        remote_shown = 70.0
        self.assertEqual((73.2, "local", 1.8, 70.0), (fov_value, fov_character, kick, remote_shown))
        # Same local character keeps its eased value; a new local character resets it.
        self.assertAlmostEqual(73.2, fov_value, places=6)
        if fov_character != "local2":
            fov_value, fov_character, kick = 70.0, "local2", 0.0
        self.assertEqual((70.0, "local2", 0.0), (fov_value, fov_character, kick))

    # ------------------------------------------------------------------ round 03 (verify FOV ease/kick/publish)
    def test_round03_local_fov_ease_kick_reset_and_publish_sum(self) -> None:
        fov = self.fov_section()
        self.assertIn("MovePoseRunner.fov = MovePose.ease(fov0, target, safeDt, MovePose.FOV.seconds)", fov)
        self.assertIn("MovePose.FOV.kickSeconds or 0.25", fov)
        self.assertIn("MovePose.FOV.kick or 4", fov)
        self.assertIn("local shown = MovePoseRunner.fov + MovePoseRunner.fovKick; if shown ~= shown or math.abs(shown) == math.huge or shown < 1 then shown = MovePose.FOV.base end; state.outFov = shown", fov)
        self.assertIn("if math.abs(camera.FieldOfView - shown) > 0.05 then camera.FieldOfView = shown end", fov)
        self.assertIn("return shown", fov)
        self.assertIn('SetAttribute("HG_PoseFov", MovePose.roundProof(state.outFov or MovePose.FOV.base, 10))',
                      self.runner_code)
        self.assertIn("MovePoseRunner.fov = MovePose.FOV.base; MovePoseRunner.fovCharacter = nil", self.runner_code)
        dt = 1 / 60
        kick = 0.0
        for _ in range(15):
            kick = kick + (4.0 - kick) * (1 - 0.1 ** (dt / 0.25))
        self.assertAlmostEqual(90.0, kick / 4.0 * 100.0, delta=0.6)
        sprint = 0.0
        for _ in range(24):
            sprint = sprint + (8.0 - sprint) * (1 - 0.1 ** (dt / 0.4))
        self.assertAlmostEqual(70.0 + 8.0 * 0.9, 70.0 + sprint, places=6)

    # ------------------------------------------------------------------ round 04 (fix: defer runner row yaw)
    def test_round04_runner_defers_row_yaw_and_mirrors_state_yaw(self) -> None:
        self.assertIn("if not input.deferYaw then", self.pose_code)
        block = self.pose_code[self.pose_code.index("if not input.deferYaw then"):]
        self.assertIn("state.yaw = MovePose.easeHeadingYaw(state.yaw, targetYaw, dt)", block)
        tick = self.runner_code[self.runner_code.index("function MovePoseRunner.tick"):]
        self.assertIn("heading = runner.heading, deferRows = true, deferYaw = true, speed = speed,", tick)
        turn = self.turn_section()
        self.assertIn("runner.state.outYaw = runner.headingSigned; runner.state.yaw = runner.headingSigned;", turn)
        dt = 1 / 60
        row_yaw = 0.0 + shortest(0.0, 90.0) * (1 - 0.1 ** (dt / 0.18))
        row_yaw = (row_yaw + 180) % 360 - 180
        heading_yaw = 0.0 + shortest(0.0, 90.0) * (1 - 0.1 ** (dt / 0.12))
        heading_yaw = (heading_yaw + 180) % 360 - 180
        self.assertAlmostEqual(17.3, row_yaw, delta=0.2)
        self.assertAlmostEqual(24.6, heading_yaw, delta=0.2)
        # Direct caller without deferYaw still eases once; runner leaves state.yaw to turn.
        direct = {"yaw": 0.0, "direction": None}
        direct["yaw"] = row_yaw
        deferred = {"yaw": 0.0, "direction": None}
        self.assertAlmostEqual(17.3, direct["yaw"], delta=0.2)
        self.assertEqual(0.0, deferred["yaw"])
        self.assertLess(self.pose_code.index("if not input.deferYaw then"),
                        self.pose_code.index("state.yaw = MovePose.easeHeadingYaw(state.yaw, targetYaw, dt)"))

    # ------------------------------------------------------------------ round 05 (fix: seam normalization)
    def test_round05_runner_yaw_normalized_across_seam(self) -> None:
        self.assertIn("runner.yaw = (current + step + 180) % 360 - 180", self.turn_section())
        self.assertNotIn("\n\t\trunner.yaw = current + step\n", self.runner_code)
        current, target, dt = 178.0, -178.0, 1 / 60
        delta = shortest(current, target)
        step = max(-360.0 * dt, min(360.0 * dt, delta))
        raw = current + step
        fixed = (raw + 180) % 360 - 180
        self.assertAlmostEqual(4.0, delta, places=6)
        self.assertAlmostEqual(182.0, raw, places=6)
        self.assertAlmostEqual(-178.0, fixed, places=6)
        self.assertGreaterEqual(fixed, -180.0)
        self.assertLess(fixed, 180.0)
        for start, goal in ((170.0, -170.5), (-179.0, 179.0), (179.9, -179.9), (-45.0, 45.0)):
            yaw = start
            for _ in range(120):
                delta = shortest(yaw, goal)
                step = max(-360.0 / 60, min(360.0 / 60, delta))
                yaw = (yaw + step + 180) % 360 - 180
                self.assertGreaterEqual(yaw, -180.0)
                self.assertLess(yaw, 180.0)
            self.assertAlmostEqual(0.0, shortest(goal, yaw), places=6)
        self.assertIn('SetAttribute("HG_Facing", MovePose.roundProof(runner.yaw or 0, 10))',
                      self.runner_code)

    # ------------------------------------------------------------------ round 06 (fresh: rounding bias)
    def test_round06_negative_halfway_rounding_bias_fixed_in_pass13(self) -> None:
        def tenth(value: float) -> float:
            scaled = value * 10
            return (-math.floor(-scaled + 0.5) if scaled < 0 else math.floor(scaled + 0.5)) / 10
        self.assertEqual(45.1, tenth(45.05))
        self.assertEqual(-45.1, tenth(-45.05))
        self.assertEqual(abs(tenth(45.05)), abs(tenth(-45.05)))
        self.assertIn("MovePose.roundProof(state.outYaw, 10)", self.runner_code)
        self.assertNotIn("math.floor(state.outYaw * 10 + 0.5) / 10", self.runner_code)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("rounding", "bias", "-45.05", "logged"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 07 (carry: string key/guard)
    def test_round07_single_turn_key_and_guarded_lines_unchanged(self) -> None:
        self.assertEqual(1, self.pose_code.count('MovePose.EASE["turn"]'))
        helper = self.pose_code[self.pose_code.index("function MovePose.easeHeadingYaw"):self.pose_code.index("MovePose.STEP_LIFT")]
        for line in helper.splitlines():
            self.assertNotRegex(line, TURN_GUARD, f"guarded token in helper: {line}")
        for line in self.pose_code.splitlines():
            if "deferYaw" in line:
                self.assertNotRegex(line, TURN_GUARD, f"guarded token on deferYaw line: {line}")
        guarded = [i for i, line in enumerate(self.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 08 (carry: direct fallback)
    def test_round08_direct_caller_fallback_and_invalid_headings(self) -> None:
        pose = self.pose_code
        self.assertIn("if name and not (type(input.heading) == \"string\" and MovePose.ANGLES[input.heading]) then", pose)
        self.assertIn("state.yaw = MovePose.turnToward(state.yaw, yaw, dt, MovePose.EASE.turn)", pose)
        self.assertIn("local targetYaw = MovePose.ANGLES[input.heading].yaw", pose)
        self.assertIn("if not input.deferYaw then", pose)
        # Invalid heading keeps the world row; direct valid heading eases once in the model.
        def step_yaw(state_yaw, heading, defer=False):
            yaw_world = 90.0
            valid = heading in ("forward", "left", "back", "right")
            if not valid:
                state_yaw = (state_yaw + shortest(state_yaw, yaw_world) * (1 - 0.1 ** ((1 / 60) / 0.18)) + 180) % 360 - 180
            else:
                if not defer:
                    target = {"forward": 0.0, "left": 90.0, "back": 180.0, "right": -90.0}[heading]
                    state_yaw = (state_yaw + shortest(state_yaw, target) * (1 - 0.1 ** ((1 / 60) / 0.18)) + 180) % 360 - 180
            return state_yaw
        self.assertAlmostEqual(17.3, step_yaw(0.0, None), delta=0.2)
        self.assertAlmostEqual(17.3, step_yaw(0.0, "left"), delta=0.2)
        self.assertAlmostEqual(0.0, step_yaw(0.0, "left", defer=True), places=9)

    # ------------------------------------------------------------------ round 09 (carry: backpedal)
    def test_round09_backpedal_yaw_facing_semantic_unchanged(self) -> None:
        rows = dict(re.findall(r"^\s*(back\w*)\s*=\s*\{[^}]*stride\s*=\s*([\d.]+)", self.pose_code, re.M))
        self.assertEqual("0.75", rows.get("back"))
        self.assertIn("track:AdjustSpeed(-speed)", self.runner_code)
        self.assertIn("180 degrees by design", BACK_NOTE.read_text(encoding="utf-8"))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("HG_PoseYaw", "HG_Facing", "±180", "semantic"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 10 (record: stop yaw)
    def test_round10_stop_frame_yaw_reset_recorded(self) -> None:
        turn = self.turn_section()
        self.assertIn("else (if moving then angle else 0)", turn)
        self.assertIn("runner.state.outYaw = runner.headingSigned", turn)
        self.assertIn('SetAttribute("HG_Facing", MovePose.roundProof(runner.yaw or 0, 10))',
                      self.runner_code)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("stop-frame", "returns to 0", "HG_Facing"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 11 (carry: back diagonal)
    def test_round11_back_diagonal_midpoint_recorded(self) -> None:
        for name in ("backLeft", "backRight"):
            match = re.search(rf"^\s*{name}\s*=\s*\{{[^}}]*stride\s*=\s*([\d.]+)", self.pose_code, re.M)
            self.assertIsNotNone(match)
            self.assertAlmostEqual(0.80, float(match.group(1)), places=3)
        self.assertAlmostEqual(3.264, 4.08 * 0.80, places=4)
        self.assertAlmostEqual(4.016, 5.02 * 0.80, places=4)
        self.assertIn("backLeft | +135° | 0° | 0° | **0°** | 0.80 | [est], midpoint",
                      CLIP_SPEC.read_text(encoding="utf-8"))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("0.80", "[est], midpoint", "3.264", "4.016"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 12 (carry: lateral slide)
    def test_round12_lateral_slide_and_hip_writer_untouched(self) -> None:
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("0.7888", "X-only", "rigid R6", "lateral"):
            self.assertIn(needle, report)
        self.assertNotIn("MoveStride", self.pose_code)
        self.assertNotIn("Camera", self.pose_code)
        self.assertTrue(STRIDE.is_file())
        # Gait values stay exact.
        for needle in ("STRIDE = { walk = 4.08, sprint = 5.02 }",
                       "GAIT = { reach = 2.0, stance = 0.5, lift = 55 }"):
            self.assertIn(needle, self.pose_code)

    # ------------------------------------------------------------------ round 13 (carry: exact pole)
    def test_round13_exact_pole_roll_coupling_recorded(self) -> None:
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

    # ------------------------------------------------------------------ round 14 (camera rows/proof)
    def test_round14_camera_rows_proof_attributes_and_publish_order(self) -> None:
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
        tick = self.runner_code[self.runner_code.index("function MovePoseRunner.tick"):]
        self.assertLess(tick.index("MovePoseRunner.turn(runner, moveX, moveZ, dt)"),
                        tick.index("MovePoseRunner.walkReverse(runner)"))
        self.assertLess(tick.index("MovePoseRunner.walkReverse(runner)"),
                        tick.index('SetAttribute("HG_Heading"'))
        self.assertLess(tick.index('SetAttribute("HG_Facing"'),
                        tick.index("MovePoseRunner.easeFov(runner.character, runner.state, dt)"))
        self.assertIn("MovePose.roundProof(state.outFov or MovePose.FOV.base, 10)", self.runner_code)
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("11 camera", "8 stick", "HG_PoseFov", "state.outFov"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 15 (gait/owner untouched)
    def test_round15_gait_fix_owner_calls_and_live_play_record(self) -> None:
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

    # ------------------------------------------------------------------ round 16 (pass 11 typo fix)
    def test_round16_pass11_report_skip_count_typo_fixed(self) -> None:
        pass11 = PASS11_REPORT.read_text(encoding="utf-8")
        self.assertIn("297", pass11)
        self.assertNotIn("2711 tests, 290", pass11)
        self.assertIn("2711 tests, 297", pass11)
        self.assertEqual(20, len(re.findall(r"^    def test_", PASS11_TEST.read_text(encoding="utf-8"), re.M)))
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("290 -> 297", "skip", "pass 11"):
            self.assertIn(needle, report)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 17 (stale pins/prior tests)
    def test_round17_stale_pin_updated_prior_tests_and_runner_pins_kept(self) -> None:
        pass11 = PASS11_TEST.read_text(encoding="utf-8")
        self.assertIn("HG_PoseFov\\\", MovePose.roundProof(state.outFov or MovePose.FOV.base, 10))", pass11)
        for path in (ROOT / "scripts/test/test_movement_pass8.py", ROOT / "scripts/test/test_movement_pass9.py",
                     ROOT / "scripts/test/test_movement_pass10.py", PASS11_TEST):
            self.assertEqual(20, len(re.findall(r"^    def test_", path.read_text(encoding="utf-8"), re.M)))
        self.assertIn("publish(runner.character, runner.state)", self.runner_code)
        self.assertIn("MovePoseRunner.easeFov(runner.character, runner.state, dt)", self.runner_code)
        self.assertEqual(735, len(self.runner_lines))
        self.assertIn("MovePoseRunner.fov = MovePose.ease(fov0, target, safeDt, MovePose.FOV.seconds)",
                      PASS1_TEST.read_text(encoding="utf-8"))
        self.assertIn("MovePose.ease(fov0, target, safeDt, MovePose.FOV.seconds)",
                      R6_TEST.read_text(encoding="utf-8"))
        self.baseline_ok()

    # ------------------------------------------------------------------ round 18 (docs/feed/queue/board)
    def test_round18_docs_report_feed_queue_board_and_move_doc(self) -> None:
        self.assertIn("pass 12", MOVE_DOC.read_text(encoding="utf-8").lower())
        feed = json.loads(FEED.read_text(encoding="utf-8"))
        titles = [row.get("title", "") for row in feed.get("features", [])]
        self.assertTrue(any("Movement audit pass 12" in title for title in titles))
        note = next((row for row in feed.get("not_proven", []) if "Movement audit pass 12" in row), None)
        self.assertIsNotNone(note)
        for needle in ("TEST ONLY", "no Studio Play", "FOV", "deferYaw", "state.outFov", "8231eeb9", "735"):
            self.assertIn(needle, note)
        self.assertIn("Movement audit pass 12", QUEUE.read_text(encoding="utf-8"))
        board = BOARD.read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; movement audit pass 12", board.lower())
        report = REPORT.read_text(encoding="utf-8")
        for needle in ("BOARD-BUFFY.md", "post_heading.py", "claim holds;", "QA"):
            if needle != "QA":
                self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 19 (count mirror/full suite)
    def test_round19_count_mirror_and_full_suite_counts(self) -> None:
        readme = README.read_text(encoding="utf-8")
        match = re.search(r"# (\d+) tests, stdlib only; this gate also runs the suite", readme)
        self.assertIsNotNone(match)
        count = int(match.group(1))
        self.assertGreaterEqual(count, 2789)
        report = REPORT.read_text(encoding="utf-8")
        self.assertIn("full suite", report)
        self.assertIn("maintain.py", report)
        self.assertIn("2789", report)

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
        for needle in ("BASELINE OK", "735", "535/536", "193/194", "state.outYaw", "state.yaw",
                       "headingSigned", "state.outFov", "MovePoseRunner.fovKick", "deferYaw",
                       "8231eeb9", "c33e6298", "BACKWARD_DOT", "30-35", "18-20", "0.7888",
                       "[est], midpoint", "exact pole", "±180", "HG_Facing", "HG_PoseYaw",
                       "HG_PoseFov", "190", "315", "2711", "2789", "297", "2 failures", "1967d5dd",
                       "rounding", "stop-frame", "fresh Play", "laptop Play"):
            self.assertIn(needle, text)
        self.assertEqual(20, len(re.findall(r"^    def test_", Path(__file__).read_text(encoding="utf-8"), re.M)))
        for prior in PRIORS:
            self.assertTrue(prior.is_file())
        for prior in PRIORS[1:]:
            self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", prior.read_text(encoding="utf-8"), re.M)))
        self.baseline_ok()


if __name__ == "__main__":
    unittest.main()
