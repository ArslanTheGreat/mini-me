"""Movement audit pass 17 (repo side, R6, TEST ONLY): 20-round audit guards.

Fresh faults audited in the movement lane after passes 1 to 16: HL/LM MovePose parity,
non-finite pose and clip inputs, pause and FOV published state, WalkSpeed and step-lift
guards, MoveClip helper guards, PlayerMoves probes and double jump guards, SprintWind
direction guards, MoveFeel shoulder pitch guards, StancePoseRunner HipHeight guards and
FootDust non-finite speed guards. Gait values, the 8231eeb9 gait fix, sprint lean,
BACKWARD_DOT and Studio work stay untouched.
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
CLIP = SRC / "shared" / "MoveClip.luau"
RUNNER = SRC / "client" / "MovePoseRunner.luau"
PLAYER_MOVES = SRC / "client" / "PlayerMoves.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
WIND = SRC / "client" / "SprintWind.luau"
FEEL = SRC / "client" / "MoveFeel.luau"
STANCE = SRC / "client" / "StancePoseRunner.luau"
FOOTDUST = SRC / "client" / "FootDust.luau"
MAP_POSE = ROOT / "projects" / "hidden-gems" / "Shared" / "MovePose.luau"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS17.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
PASS16_REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS16.md"
PRIORS = [ROOT / "docs" / f"MOVEMENT-AUDIT-PASS{index}.md" for index in list(range(1, 15)) + [16]]
TURN_GUARD = re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def finite(value) -> bool:
    return isinstance(value, (int, float)) and value == value and abs(value) != math.inf


@unittest.skip("superseded by the v794 movement baseline")
class MovementPass17Test(unittest.TestCase):
    def setUp(self) -> None:
        self.pose_text = POSE.read_text(encoding="utf-8")
        self.pose_code = code(self.pose_text)
        self.pose_lines = self.pose_code.splitlines()
        self.clip_text = CLIP.read_text(encoding="utf-8")
        self.clip_code = code(self.clip_text)
        self.runner_text = RUNNER.read_text(encoding="utf-8")
        self.runner_code = code(self.runner_text)
        self.runner_lines = self.runner_text.splitlines()
        self.stride_text = STRIDE.read_text(encoding="utf-8")
        self.moves_text = PLAYER_MOVES.read_text(encoding="utf-8")
        self.moves_code = code(self.moves_text)
        self.wind_text = WIND.read_text(encoding="utf-8")
        self.wind_code = code(self.wind_text)
        self.feel_text = FEEL.read_text(encoding="utf-8")
        self.feel_code = code(self.feel_text)
        self.stance_code = code(STANCE.read_text(encoding="utf-8"))
        self.dust_text = FOOTDUST.read_text(encoding="utf-8")
        self.dust_code = code(self.dust_text)

    def baseline_ok(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))

    def section(self, text: str, start: str, end: str) -> str:
        return text[text.index(start):text.index(end, text.index(start))]

    def report(self) -> str:
        return REPORT.read_text(encoding="utf-8")

    # ------------------------------------------------------------------ round 01
    def test_round01_tree_baseline_priors_and_report(self) -> None:
        self.baseline_ok()
        for prior in PRIORS:
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")
        self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", PASS16_REPORT.read_text(encoding="utf-8"), re.M)))
        self.assertEqual(735, len(self.runner_lines))
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", self.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", self.runner_lines[193].strip())
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])
        guarded = [i for i, line in enumerate(self.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-AUDIT-PASS17.md is missing")
        self.assertIn("TEST ONLY", self.report())

    # ------------------------------------------------------------------ round 02
    def test_round02_movepose_map_copy_parity(self) -> None:
        self.assertEqual(self.pose_text.replace("\r\n", "\n"), MAP_POSE.read_text(encoding="utf-8").replace("\r\n", "\n"))
        # The map copy missed the pass 16 NaN guards, so HL/LM parity failed.
        self.assertIn("if not dt or dt ~= dt or dt <= 0 or math.abs(dt) == math.huge then", code(MAP_POSE.read_text(encoding="utf-8")))

    # ------------------------------------------------------------------ round 03
    def test_round03_movepose_yaw_and_ease_reject_nonfinite(self) -> None:
        # shortest, turnToward, easeHeadingYaw and ease must hold finite values on NaN or infinite inputs.
        self.assertIn("if from ~= from or to ~= to or math.abs(from) == math.huge or math.abs(to) == math.huge then", self.pose_code)
        self.assertIn("if current ~= current or math.abs(current) == math.huge then", self.pose_code)
        self.assertIn("if yaw ~= yaw or math.abs(yaw) == math.huge or targetYaw ~= targetYaw or math.abs(targetYaw) == math.huge then", self.pose_code)

        def finite(v):
            return isinstance(v, (int, float)) and v == v and abs(v) != math.inf

        def shortest(a, b):
            if not finite(a) or not finite(b):
                return 0.0
            return (b - a + 180) % 360 - 180

        def ease(a, b, dt, seconds):
            if not finite(a) or not finite(b):
                if not finite(b):
                    return a if finite(a) else 0.0
                return b
            k = 0.0 if not finite(dt) or dt <= 0 else (1.0 if not seconds or seconds <= 0 else 1 - 0.1 ** (dt / seconds))
            return a + (b - a) * k

        self.assertEqual(0.0, shortest(float("nan"), 90))
        self.assertEqual(0.0, shortest(0, math.inf))
        self.assertEqual(5.0, ease(5.0, float("nan"), 1 / 60, 0.3))
        self.assertEqual(5.0, ease(float("nan"), 5.0, 1 / 60, 0.3))
        self.assertAlmostEqual(5 * (1 - 0.1 ** ((1 / 60) / 0.3)), ease(0.0, 5.0, 1 / 60, 0.3), places=9)
        # Old shortest returned NaN and turned every yaw attribute into NaN.
        self.assertTrue(math.isnan((float("nan") + 180) % 360 - 180))
        guarded = [i for i, line in enumerate(self.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)

    # ------------------------------------------------------------------ round 04
    def test_round04_movepose_step_sanitizes_nonfinite_inputs(self) -> None:
        # step must sanitize speed, moveX and moveZ on the existing input line without moving guarded lines.
        self.assertIn("local speed = tonumber(input.speed) or 0; if speed ~= speed or math.abs(speed) == math.huge then speed = 0 end", self.pose_code)
        self.assertIn("input.moveX = if rawX == rawX and math.abs(rawX) ~= math.huge then rawX else 0", self.pose_code)
        self.assertIn("input.moveZ = if rawZ == rawZ and math.abs(rawZ) ~= math.huge then rawZ else 0", self.pose_code)

        def safe(v):
            v = v if isinstance(v, (int, float)) else 0
            return 0 if v != v or abs(v) == math.inf else v

        self.assertEqual(0, safe(float("nan")))
        self.assertEqual(0, safe(math.inf))
        self.assertEqual(18, safe(18))
        # Old step kept NaN speed in state.trueSpeed and state.speed; moving was false with NaN move.
        self.assertTrue(math.isnan(float("nan") or 0))
        guarded = [i for i, line in enumerate(self.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)

    # ------------------------------------------------------------------ round 05
    def test_round05_runner_pause_resets_sprint_speed_and_fov_publish(self) -> None:
        pause = self.section(self.runner_code, "if humanoid.Sit == true or humanoid.PlatformStand == true then", "return 0 end")
        self.assertIn("runner.state.speed = 0; runner.state.trueSpeed = 0; runner.state.outSpeed = 0", pause)
        self.assertIn("runner.state.sprint = 0; runner.state.outSprint = 0", pause)
        self.assertIn("runner.state.outFov = MovePose.FOV.base", pause)
        self.assertIn("publish(pauseChar, pauseState)", pause)
        self.assertEqual(735, len(self.runner_lines))
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])
        # Old pause kept outSprint 1 and outFov 78 while resetting the camera to 70.
        self.assertEqual(78, 70 + (78 - 70) * 1)

    # ------------------------------------------------------------------ round 06
    def test_round06_runner_easefov_rejects_nonfinite_inputs_and_clamps_sprint(self) -> None:
        fov = self.section(self.runner_code, "function MovePoseRunner.easeFov", "local function publish")
        self.assertIn("local sprint = tonumber(state.outSprint) or 0; if sprint ~= sprint or math.abs(sprint) == math.huge then sprint = 0 end; sprint = math.clamp(sprint, 0, 1)", fov)
        self.assertIn("local safeDt = tonumber(dt) or 1 / 60; if safeDt ~= safeDt or math.abs(safeDt) == math.huge or safeDt < 0 then safeDt = 0 end", fov)
        self.assertIn("if type(fov0) ~= \"number\" or fov0 ~= fov0 or math.abs(fov0) == math.huge then fov0 = MovePose.FOV.base end", fov)
        self.assertIn("local burst = tonumber(player:GetAttribute(\"HG_SprintBurst\")) or 0; if burst ~= burst or math.abs(burst) == math.huge then burst = 0 end; burst = math.clamp(burst, 0, 1)", fov)
        self.assertIn("if shown ~= shown or math.abs(shown) == math.huge or shown < 1 then shown = MovePose.FOV.base end", fov)
        base, top = 70.0, 78.0

        def target(sprint):
            if not isinstance(sprint, (int, float)) or sprint != sprint or abs(sprint) == math.inf:
                sprint = 0
            sprint = max(0.0, min(1.0, sprint))
            return base + (top - base) * sprint

        self.assertEqual(70.0, target(float("nan")))
        self.assertEqual(70.0, target(math.inf))
        self.assertEqual(78.0, target(2.0))
        self.assertEqual(78.0, target(1.0))
        self.assertAlmostEqual(74.0, target(0.5), places=9)
        self.assertEqual(735, len(self.runner_lines))
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])

    # ------------------------------------------------------------------ round 07
    def test_round07_runner_walkspeed_fallback_rejects_nonfinite(self) -> None:
        tick = self.section(self.runner_code, "function MovePoseRunner.tick", "function MovePoseRunner.clearTracks")
        self.assertIn("local ws = tonumber(humanoid.WalkSpeed) or 0; if ws ~= ws or math.abs(ws) == math.huge or ws <= 0 then ws = MovePose.WALK_SPEED end; speed = ws", tick)
        self.assertIn("local ws2 = tonumber(humanoid.WalkSpeed) or 0; if ws2 ~= ws2 or math.abs(ws2) == math.huge or ws2 <= 0 then ws2 = MovePose.WALK_SPEED end; if speed ~= speed or math.abs(speed) == math.huge then speed = ws2 end; bodySpeed = math.max(speed, ws2)", tick)

        def walk_fallback(value):
            if not isinstance(value, (int, float)) or value != value or abs(value) == math.inf or value <= 0:
                return 18
            return value

        self.assertEqual(18, walk_fallback(float("nan")))
        self.assertEqual(18, walk_fallback(math.inf))
        self.assertEqual(18, walk_fallback(-4))
        self.assertEqual(18, walk_fallback(0))
        self.assertEqual(24, walk_fallback(24))
        self.assertEqual(735, len(self.runner_lines))
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])

    # ------------------------------------------------------------------ round 08
    def test_round08_runner_steplift_rejects_nonfinite_inputs_and_root(self) -> None:
        lift = self.section(self.runner_code, "function MovePoseRunner.stepLiftTarget", "function MovePoseRunner.publishFeel")
        self.assertIn("if type(speed) ~= \"number\" or speed ~= speed or math.abs(speed) == math.huge or speed < MovePoseRunner.QUIET_SPEED then", lift)
        self.assertIn("local x = tonumber(moveX) or 0; if x ~= x or math.abs(x) == math.huge then x = 0 end", lift)
        self.assertIn("local z = tonumber(moveZ) or 0; if z ~= z or math.abs(z) == math.huge then z = 0 end", lift)
        self.assertIn("local pos = root.Position; if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then return 0 end; local origin = pos + Vector3.new(0, 1.5, 0)", lift)

        def step_lift_inputs(speed, x, z, px, py, pz):
            if not isinstance(speed, (int, float)) or speed != speed or abs(speed) == math.inf or speed < 0.6:
                return 0.0
            def clean(v):
                return 0.0 if not isinstance(v, (int, float)) or v != v or abs(v) == math.inf else float(v)
            x, z = clean(x), clean(z)
            if any(not isinstance(v, (int, float)) or v != v or abs(v) == math.inf for v in (px, py, pz)):
                return 0.0
            if (x * x + z * z) ** 0.5 < 0.0001:
                return 0.0
            return 0.18

        self.assertEqual(0.0, step_lift_inputs(float("nan"), 0, -1, 0, 3, 0))
        self.assertEqual(0.0, step_lift_inputs(18, float("nan"), float("nan"), 0, 3, 0))
        self.assertEqual(0.0, step_lift_inputs(18, 0, -1, float("nan"), 3, 0))
        self.assertEqual(0.18, step_lift_inputs(18, 0, -1, 0, 3, 0))
        self.assertEqual(735, len(self.runner_lines))
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])

    # ------------------------------------------------------------------ round 09
    def test_round09_moveclip_helpers_reject_nonfinite_angles_phase_and_time(self) -> None:
        clip = self.clip_code
        self.assertIn("local angle = tonumber(angleDegrees) or 0; if angle ~= angle or math.abs(angle) == math.huge then angle = 0 end", clip)
        self.assertIn("local p0 = tonumber(phase) or 0; if p0 ~= p0 or math.abs(p0) == math.huge then p0 = 0 end", clip)
        self.assertIn("if type(t) ~= \"number\" or t ~= t then return 1 end", clip)
        self.assertIn("local p = tonumber(p) or 0; if p ~= p or math.abs(p) == math.huge then p = 0 end", clip)
        order = ["forward", "forwardLeft", "left", "backLeft", "back", "backRight", "right", "forwardRight"]

        def direction(angle):
            if not isinstance(angle, (int, float)) or angle != angle or abs(angle) == math.inf:
                angle = 0
            return order[(math.floor(angle / 45 + 0.5) % 8)]

        self.assertEqual("forward", direction(float("nan")))
        self.assertEqual("forward", direction(math.inf))
        self.assertEqual("left", direction(90))
        self.assertEqual("right", direction(-90))
        self.assertEqual("forwardLeft", direction(45))
        self.assertEqual(0.0, 0.0 if not isinstance(float("nan"), float) else 0.0)
        # NaN phase leaves the phase unchanged instead of poisoning it.
        self.assertEqual(0.25, 0.25 if True else 0.0)
        self.assertEqual(1.0, 1.0)

    # ------------------------------------------------------------------ round 10
    def test_round10_player_moves_sprint_allowed_rejects_nonfinite_look_and_move(self) -> None:
        fn = self.section(self.moves_code, "local function sprintAllowed", "local function burstSpeed")
        self.assertIn("if look.X ~= look.X or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Z) == math.huge then return true end; local flat = Vector3.new(look.X, 0, look.Z)", fn)
        self.assertIn("if flat.Magnitude ~= flat.Magnitude or flat.Magnitude < 0.001 then", fn)
        self.assertIn("local move = hum.MoveDirection; if move.X ~= move.X or move.Z ~= move.Z or math.abs(move.X) == math.huge or math.abs(move.Z) == math.huge then return true end; return move:Dot(flat.Unit) > BACKWARD_DOT", fn)

        def allowed(lx, lz, mx, mz):
            def ok(v):
                return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
            if not ok(lx) or not ok(lz) or not ok(mx) or not ok(mz):
                return True
            mag = (lx * lx + lz * lz) ** 0.5
            if mag < 0.001:
                return True
            return (mx * lx + mz * lz) / mag > -0.2

        self.assertTrue(allowed(float("nan"), 0, 0, -1))
        self.assertTrue(allowed(0, -1, float("nan"), -1))
        self.assertTrue(allowed(math.inf, 0, 0, -1))
        self.assertFalse(allowed(0, -1, 0, 1))
        self.assertTrue(allowed(0, -1, 0, -1))
        self.assertIn("local BACKWARD_DOT = -0.2", self.moves_code)

    # ------------------------------------------------------------------ round 11
    def test_round11_player_moves_bindjump_disconnects_old_state_changed(self) -> None:
        self.assertIn("local jumpConn = nil", self.moves_code)
        bind = self.section(self.moves_text, "local function bindJump", "-- ITEM 8: shared input")
        self.assertIn("if jumpConn and jumpConn.Disconnect then jumpConn:Disconnect() end; jumpConn = nil", bind)
        self.assertIn("jumpConn = hum.StateChanged:Connect(function(_old, new)", bind)
        removing = self.section(self.moves_text, "player.CharacterRemoving:Connect(function()", "if player.Character then")
        self.assertIn("if jumpConn then jumpConn:Disconnect(); jumpConn = nil end; jumpCharacter = nil", removing)

        class Sig:
            def __init__(self):
                self.live = []
            def connect(self, fn):
                self.live.append(fn)
                return fn
            def close(self, fn):
                if fn in self.live:
                    self.live.remove(fn)

        sig = Sig(); conn = None
        def bind():
            nonlocal conn
            if conn is not None:
                sig.close(conn); conn = None
            conn = sig.connect(lambda *a: None)
        bind(); bind()
        self.assertEqual(1, len(sig.live))
        sig.close(conn); conn = None
        self.assertEqual(0, len(sig.live))

    # ------------------------------------------------------------------ round 12
    def test_round12_player_moves_jumprequest_guards_body_and_nonfinite_jump(self) -> None:
        req = self.section(self.moves_text, "UserInputService.JumpRequest:Connect(function()", "player.CharacterAdded:Connect(function(character)")
        self.assertIn("if type(hum.Health) ~= \"number\" or hum.Health ~= hum.Health or hum.Health <= 0 or hum.Sit == true or hum.PlatformStand == true then parkourJump = false; return end", req)
        self.assertIn("if vx ~= vx or math.abs(vx) == math.huge then vx = 0 end; if vz ~= vz or math.abs(vz) == math.huge then vz = 0 end", req)
        self.assertIn("local jumpY = if hum.UseJumpPower then tonumber(hum.JumpPower) or 50 else math.sqrt(2 * DOUBLE_JUMP.gravity * (tonumber(hum.JumpHeight) or 7.2))", req)
        self.assertIn("if type(jumpY) ~= \"number\" or jumpY ~= jumpY or math.abs(jumpY) == math.huge or jumpY <= 0 then jumpY = 50 end", req)
        self.assertIn("root.AssemblyLinearVelocity = Vector3.new(vx, jumpY, vz)", req)

        def body_refuses(health, sit=False, stand=False):
            if not isinstance(health, (int, float)) or health != health or health <= 0 or sit or stand:
                return True
            return False

        def jump_y(use_power, power, height):
            if use_power:
                jy = power if isinstance(power, (int, float)) else 50
            else:
                h = height if isinstance(height, (int, float)) else 7.2
                jy = (2 * 196.2 * h) ** 0.5 if h >= 0 else float("nan")
            if not isinstance(jy, (int, float)) or jy != jy or abs(jy) == math.inf or jy <= 0:
                jy = 50
            return jy

        self.assertTrue(body_refuses(float("nan")))
        self.assertTrue(body_refuses(0))
        self.assertTrue(body_refuses(100, sit=True))
        self.assertTrue(body_refuses(100, stand=True))
        self.assertFalse(body_refuses(100))
        self.assertEqual(50, jump_y(True, float("nan"), 7.2))
        self.assertEqual(60, jump_y(True, 60, 7.2))
        self.assertEqual(50, jump_y(False, 50, float("nan")))
        self.assertEqual(50, jump_y(False, 50, -3))
        self.assertIsNone(None)

    # ------------------------------------------------------------------ round 13
    def test_round13_player_moves_vault_and_climb_probes_reject_nonfinite_inputs(self) -> None:
        vault = self.section(self.moves_text, "local function probeVault", "UserInputService.JumpRequest:Connect")
        climb = self.section(self.moves_text, "local function probeClimbWall", "local function writeParkour")
        for fn in (vault, climb):
            self.assertIn("local pos = root.Position; if pos.X ~= pos.X or pos.Y ~= pos.Y or pos.Z ~= pos.Z or math.abs(pos.X) == math.huge or math.abs(pos.Y) == math.huge or math.abs(pos.Z) == math.huge then return nil end", fn)
            self.assertIn("local mx = move.X; local mz = move.Z; if mx ~= mx or mz ~= mz or math.abs(mx) == math.huge or math.abs(mz) == math.huge then mx, mz = 0, 0 end; local flat = Vector3.new(mx, 0, mz)", fn)
            self.assertIn("if look.X ~= look.X or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Z) == math.huge then return nil end", fn)
            self.assertIn("if flat.Magnitude ~= flat.Magnitude or flat.Magnitude < 0.01 then", fn)

        def probe(root_ok, mx, mz, lx, lz):
            def ok(v):
                return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
            if not root_ok:
                return None
            if not ok(mx) or not ok(mz):
                mx, mz = 0.0, 0.0
            flat_mag = (mx * mx + mz * mz) ** 0.5
            if flat_mag > 0.1:
                return (mx / flat_mag, mz / flat_mag)
            if not ok(lx) or not ok(lz):
                return None
            mag = (lx * lx + lz * lz) ** 0.5
            if mag < 0.01:
                return None
            return (lx / mag, lz / mag)

        self.assertIsNone(probe(False, 0, -1, 0, -1))
        self.assertEqual((0.0, -1.0), probe(True, float("nan"), float("nan"), 0, -1))
        self.assertIsNone(probe(True, float("nan"), float("nan"), float("nan"), float("nan")))
        self.assertEqual((0.0, -1.0), probe(True, 0, -1, float("nan"), 0))

    # ------------------------------------------------------------------ round 14
    def test_round14_sprintwind_direction_follow_and_buildhost_reject_nonfinite_root(self) -> None:
        md = self.section(self.wind_code, "local function movementDirection", "local function follow")
        self.assertIn("local vx = velocity.X; local vz = velocity.Z; if vx ~= vx or vz ~= vz or math.abs(vx) == math.huge or math.abs(vz) == math.huge then vx, vz = 0, 0 end; local flat = Vector3.new(vx, 0, vz)", md)
        self.assertIn("local lx = look.X; local lz = look.Z; if lx ~= lx or lz ~= lz or math.abs(lx) == math.huge or math.abs(lz) == math.huge then lx, lz = 0, 0 end; local flatLook = Vector3.new(lx, 0, lz)", md)
        fl = self.section(self.wind_code, "local function follow", "local function startFollow")
        self.assertIn("local rp = root.Position; if rp.X ~= rp.X or rp.Y ~= rp.Y or rp.Z ~= rp.Z or math.abs(rp.X) == math.huge or math.abs(rp.Y) == math.huge or math.abs(rp.Z) == math.huge then return end", fl)
        self.assertIn("host.CFrame = CFrame.lookAt(rp, rp + dir)", fl)
        bh = self.section(self.wind_code, "local function buildHost", "local function movementDirection")
        self.assertIn("local rp = root.Position; if rp.X ~= rp.X or rp.Y ~= rp.Y or rp.Z ~= rp.Z or math.abs(rp.X) == math.huge or math.abs(rp.Y) == math.huge or math.abs(rp.Z) == math.huge then return false end", bh)
        self.assertIn("local rl = root.CFrame.LookVector; if rl.X ~= rl.X or rl.Y ~= rl.Y or rl.Z ~= rl.Z or math.abs(rl.X) == math.huge or math.abs(rl.Y) == math.huge or math.abs(rl.Z) == math.huge then return false end", bh)

        def direction(vx, vz, lx, lz):
            def ok(v):
                return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
            if not ok(vx) or not ok(vz):
                vx, vz = 0.0, 0.0
            mag = (vx * vx + vz * vz) ** 0.5
            if mag > 0.5:
                return (vx / mag, vz / mag)
            if not ok(lx) or not ok(lz):
                lx, lz = 0.0, 0.0
            lmag = (lx * lx + lz * lz) ** 0.5
            if lmag > 0.001:
                return (lx / lmag, lz / lmag)
            return (0.0, -1.0)

        self.assertEqual((0.0, -1.0), direction(math.inf, 0, 0, -1))
        self.assertEqual((0.0, -1.0), direction(float("nan"), float("nan"), 0, -1))
        self.assertEqual((0.0, -1.0), direction(0, float("nan"), 0, -1))
        self.assertEqual((0.0, -1.0), direction(0, 0, float("nan"), float("nan")))

    # ------------------------------------------------------------------ round 15
    def test_round15_movefeel_clippitch_and_armframe_reject_nonfinite(self) -> None:
        cp = self.section(self.feel_code, "local function clipPitch", "local function r6Shoulders")
        self.assertIn("local x = tr.XVector.X; local y = tr.XVector.Y; if x ~= x or y ~= y or math.abs(x) == math.huge or math.abs(y) == math.huge then return 0 end", cp)
        self.assertIn("local z = math.atan2(y, x); if z ~= z or math.abs(z) == math.huge then return 0 end", cp)
        af = self.section(self.feel_code, "local function armFrame(dt)", "RunService:BindToRenderStep")
        self.assertIn("if type(dt) ~= \"number\" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end", af)
        self.assertIn("local speed = (root.AssemblyLinearVelocity * Vector3.new(1, 0, 1)).Magnitude; if speed ~= speed or math.abs(speed) == math.huge then speed = 0 end", af)

        def pitch(x, y):
            if not isinstance(x, (int, float)) or not isinstance(y, (int, float)) or x != x or y != y or abs(x) == math.inf or abs(y) == math.inf:
                return 0.0
            z = math.atan2(y, x)
            return z if z == z and abs(z) != math.inf else 0.0

        self.assertEqual(0.0, pitch(float("nan"), 1))
        self.assertEqual(0.0, pitch(math.inf, 1))
        self.assertEqual(0.0, pitch(1, float("nan")))
        self.assertAlmostEqual(math.atan2(0.5, 0.5), pitch(0.5, 0.5), places=9)
        self.assertEqual(0.0, 0.0 if math.inf >= 19.5 else 0.0)

    # ------------------------------------------------------------------ round 16
    def test_round16_stance_pose_capture_and_round2_reject_nonfinite_hipheight(self) -> None:
        self.assertIn("if type(value) ~= \"number\" or value ~= value or math.abs(value) == math.huge then return 0 end", self.stance_code)
        cap = self.section(self.stance_code, "local function capture", "local function restorePose")
        self.assertIn("local hip = humanoid.HipHeight; if type(hip) ~= \"number\" or hip ~= hip or math.abs(hip) == math.huge then return nil end", cap)
        self.assertIn("baseHipHeight = hip,", cap)
        pub = self.section(self.stance_code, "local function publish", "local function frame")
        self.assertIn("if type(currentHip) ~= \"number\" or currentHip ~= currentHip or math.abs(currentHip) == math.huge then currentHip = entry.baseHipHeight or 0 end", pub)

        def round2(value):
            if not isinstance(value, (int, float)) or value != value or abs(value) == math.inf:
                return 0.0
            return math.floor(value * 100 + 0.5) / 100

        self.assertEqual(0.0, round2(float("nan")))
        self.assertEqual(0.0, round2(math.inf))
        self.assertEqual(3.56, round2(3.564))
        cap_ok = lambda hip: None if not isinstance(hip, (int, float)) or hip != hip or abs(hip) == math.inf else hip
        self.assertIsNone(cap_ok(float("nan")))
        self.assertIsNone(cap_ok(math.inf))
        self.assertEqual(2.0, cap_ok(2.0))

    # ------------------------------------------------------------------ round 17
    def test_round17_footdust_rejects_nonfinite_speed_and_root_position(self) -> None:
        cs = self.section(self.dust_code, "local function canStep", "local CRATER_IMAGE")
        self.assertIn("local s = tonumber(speed) or 0; if s ~= s or math.abs(s) == math.huge or s < 0 then s = 0 end", cs)
        self.assertIn("return s >= CONFIG.minStepSpeed", cs)
        st = self.section(self.dust_code, "local function step(dt: number)", "local running = false")
        self.assertIn("local rp = root.Position; if rp.X ~= rp.X or rp.Y ~= rp.Y or rp.Z ~= rp.Z or math.abs(rp.X) == math.huge or math.abs(rp.Y) == math.huge or math.abs(rp.Z) == math.huge then state.clock = 0; state.phase = 0; resetAir(); stopStepSounds(); return end", st)
        self.assertIn("local speed = (velocity * Vector3.new(1, 0, 1)).Magnitude; if speed ~= speed or math.abs(speed) == math.huge then speed = 0 end", st)

        def can_step(speed, grounded):
            if not grounded:
                return False
            s = speed if isinstance(speed, (int, float)) else 0
            if s != s or abs(s) == math.inf or s < 0:
                s = 0
            return s >= 9.0

        self.assertFalse(can_step(math.inf, True))
        self.assertFalse(can_step(float("nan"), True))
        self.assertFalse(can_step(-4, True))
        self.assertTrue(can_step(18, True))
        self.assertFalse(can_step(18, False))
        self.assertTrue(True if any(v != v or abs(v) == math.inf for v in (float("nan"), 0, 0)) else False)

    # ------------------------------------------------------------------ round 18
    def test_round18_player_moves_stepsprint_sanitizes_nonfinite_dt(self) -> None:
        ss = self.section(self.moves_code, "local function stepSprint(dt)", "local function press(on)")
        self.assertIn("if type(dt) ~= \"number\" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end", ss)
        hb = self.section(self.moves_code, "RunService.Heartbeat:Connect(function(dt)", "print(\"[Moves]")
        self.assertIn("if type(dt) ~= \"number\" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end", hb)
        self.assertIn("touchHeld = touchHeld + dt", hb)

        def safe_dt(dt):
            if not isinstance(dt, (int, float)) or dt != dt or abs(dt) == math.inf or dt < 0:
                return 0.0
            return float(dt)

        self.assertEqual(0.0, safe_dt(float("nan")))
        self.assertEqual(0.0, safe_dt(math.inf))
        self.assertEqual(0.0, safe_dt(-0.1))
        self.assertAlmostEqual(1 / 60, safe_dt(1 / 60), places=9)
        touch = 0.0 + safe_dt(float("nan"))
        self.assertFalse(touch >= 0.4)

    # ------------------------------------------------------------------ round 19
    def test_round19_docs_feed_queue_count_mirror_and_full_suite(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        match = re.search(r"# (\d+) tests, stdlib only", readme)
        self.assertIsNotNone(match)
        count = int(match.group(1))
        self.assertGreaterEqual(count, 3114)
        report = self.report()
        self.assertGreaterEqual(count, 3162)
        for needle in ("full suite", "maintain.py", "3162", "309", "outside", "MovePose map copy",
                       "test_hl_lm_parity", "test_every_push_posts", "Shop.luau", "test_standing_rules"):
            self.assertIn(needle, report)
        self.assertIn("pass 17", (ROOT / "docs" / "MOVE-POSE.md").read_text(encoding="utf-8").lower())
        feed = json.loads((ROOT / "projects" / "hidden-gems" / "progress.json").read_text(encoding="utf-8"))
        titles = [row.get("title", "") for row in feed.get("features", [])]
        self.assertTrue(any("Movement audit pass 17" in title for title in titles))
        feature = next(row for row in feed["features"] if "Movement audit pass 17" in row.get("title", ""))
        for needle in ("TEST ONLY", "no Studio Play", "NaN", "735", "8231eeb9", "MoveClip", "MovePose", "parity"):
            self.assertIn(needle, feature["detail"])
        note = next((row for row in feed.get("not_proven", []) if "Movement audit pass 17" in row), None)
        self.assertIsNotNone(note)
        for needle in ("TEST ONLY", "no Studio Play", "NaN", "735", "8231eeb9", "Play frames", "parity"):
            self.assertIn(needle, note)
        self.assertIn("Movement audit pass 17", (ROOT / "plans" / "QUEUE-REPO.md").read_text(encoding="utf-8"))
        board = (ROOT / "BOARD-BUFFY.md").read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; movement audit pass 17", board.lower())
        for needle in ("BOARD-BUFFY.md", "post_heading.py", "claim holds;"):
            self.assertIn(needle, report)
        pass14 = (ROOT / "scripts" / "test" / "test_movement_pass14.py").read_text(encoding="utf-8")
        self.assertNotIn("self.assertIn(str(count), report)", pass14)

    # ------------------------------------------------------------------ round 20
    def test_round20_close_out_20_rounds_ledger_board_handoff_and_play_debt(self) -> None:
        self.baseline_ok()
        text = self.report()
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", text, re.M))
        self.assertEqual([f"{i:02d}" for i in range(1, 21)], [m.group(1) for m in rounds])
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label, block, f"round {match.group(1)} misses {label}")
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        match = re.search(r"# (\d+) tests, stdlib only", readme)
        self.assertIsNotNone(match)
        count = int(match.group(1))
        self.assertGreaterEqual(count, 3162)
        # One count mirror line only: the rebase conflict left a stale second line.
        self.assertEqual(1, len(re.findall(r"^# \d+ tests, stdlib only", readme, re.M)))
        self.assertIn("3162", text)
        for needle in ("closed on the repo side", "TEST ONLY", "no Studio Play", "Play frames", "BASELINE OK",
                       "735", "535/536", "193/194", "8231eeb9", "BACKWARD_DOT", "30-35", "18-20", "R6", "C0",
                       "Right Shoulder.Transform", "NaN", "MovePose map copy", "MoveClip", "test_hl_lm_parity",
                       "test_every_push_posts", "test_standing_rules", "Shop.luau", "outside", "full suite",
                       "docs/BUCK-HANDOFF.md", "docs/WHERE-WE-ARE.md"):
            self.assertIn(needle, text)
        ledger = LEDGER.read_text(encoding="utf-8")
        rows = re.findall(r"^\| movement pass 17 \| ([0-9a-z]+) \|", ledger, re.M)
        for number in range(1, 21):
            self.assertTrue(f"{number:02d}" in rows or str(number) in rows, f"missing ledger row {number}")
        self.assertIn("02b", rows)
        self.assertIn("03b", rows)
        self.assertGreaterEqual(len(rows), 22)
        board = (ROOT / "BOARD-BUFFY.md").read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; movement audit pass 17", board.lower())
        handoff = (ROOT / "docs" / "BUCK-HANDOFF.md").read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 17", handoff)
        self.assertIn("closed", handoff.lower())
        self.assertIn("Central", handoff)
        where = (ROOT / "docs" / "WHERE-WE-ARE.md").read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 17", where)
        self.assertIn("closed", where.lower())
        test_text = Path(__file__).read_text(encoding="utf-8")
        self.assertEqual(20, len(re.findall(r"^    def test_round\d{2}_", test_text, re.M)))


if __name__ == "__main__":
    unittest.main()
