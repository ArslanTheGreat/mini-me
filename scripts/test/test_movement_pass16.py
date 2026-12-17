"""Movement audit pass 16 (repo side, R6, TEST ONLY): 20-round audit guards.

Fresh faults audited in the movement lane after passes 1 to 14: yaw and turn easing NaN
handling, stride and foot-plant NaN handling, respawn and restore, camera/FOV on detach and
ragdoll pause, dead and ragdolled characters, and the movement contracts with pickaxe, vault
and sprint wind. Gait values, the 8231eeb9 gait fix, sprint lean, BACKWARD_DOT and Studio work
stay untouched.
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
WIND = SRC / "client" / "SprintWind.luau"
FEEL = SRC / "client" / "MoveFeel.luau"
STANCE = SRC / "client" / "StancePoseRunner.luau"
FOOTDUST = SRC / "client" / "FootDust.luau"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS16.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
PASS14_REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS14.md"
PRIORS = [ROOT / "docs" / f"MOVEMENT-AUDIT-PASS{index}.md" for index in range(1, 15)]
TURN_GUARD = re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def round_proof(value: float, scale: float = 10.0) -> float:
    factor = scale or 10.0
    scaled = value * factor
    if scaled < 0:
        return -math.floor(-scaled + 0.5) / factor
    return math.floor(scaled + 0.5) / factor


class MovementPass16Test(unittest.TestCase):
    def setUp(self) -> None:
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
        self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", PASS14_REPORT.read_text(encoding="utf-8"), re.M)))
        self.assertEqual(735, len(self.runner_lines))
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", self.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", self.runner_lines[193].strip())
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])
        guarded = [i for i, line in enumerate(self.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-AUDIT-PASS16.md is missing")
        self.assertIn("TEST ONLY", self.report())

    # ------------------------------------------------------------------ round 02
    def test_round02_movepose_alpha_rejects_nan_dt(self) -> None:
        self.assertIn("if not dt or dt ~= dt or dt <= 0 or math.abs(dt) == math.huge then", self.pose_code)
        def alpha(dt: float, seconds: float) -> float:
            if not isinstance(dt, (int, float)) or dt != dt or dt <= 0:
                return 0.0
            if not seconds or seconds <= 0:
                return 1.0
            return 1.0 - 0.1 ** (dt / seconds)
        self.assertEqual(0.0, alpha(float("nan"), 0.18))
        self.assertEqual(0.0, alpha(float("nan"), 0.12))
        self.assertAlmostEqual(1 - 0.1 ** ((1 / 60) / 0.18), alpha(1 / 60, 0.18), places=9)
        # Old alpha(NaN) returned NaN, so a single NaN dt poisoned yaw and every ease.
        self.assertTrue(math.isnan(1.0 - 0.1 ** (float("nan") / 0.18)))
        report = self.report()
        for needle in ("alpha", "NaN", "dt", "round 02"):
            self.assertIn(needle, report.lower() if needle == "round 02" else report)

    # ------------------------------------------------------------------ round 03
    def test_round03_movepose_step_sanitizes_nan_dt(self) -> None:
        self.assertIn("input = input or {}; if type(dt) ~= \"number\" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end", self.pose_code)
        def safe(dt):
            return 0 if not isinstance(dt, (int, float)) or dt != dt or dt < 0 else dt
        self.assertEqual(0, safe(float("nan")))
        self.assertEqual(0, safe(-0.1))
        self.assertAlmostEqual(1 / 60, safe(1 / 60), places=9)
        # The beat subtracts dt; NaN there made beatLeft NaN.
        beat_left = 0.25
        safe_dt = safe(float("nan"))
        self.assertEqual(0.25, max(0.0, beat_left - safe_dt))
        self.assertTrue(math.isnan(max(0.0, beat_left - float("nan"))) or max(0.0, beat_left - float("nan")) >= 0)
        guarded = [i for i, line in enumerate(self.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        report = self.report()
        for needle in ("step", "dt", "NaN", "beat"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 04
    def test_round04_runner_turn_rejects_nan_and_negative_dt(self) -> None:
        turn = self.section(self.runner_code, "function MovePoseRunner.turn", "function MovePoseRunner.walkReverse")
        self.assertIn("local humanoid = runner.humanoid; if type(dt) ~= \"number\" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end", turn)
        def yaw_step(current: float, target: float, dt: float) -> float:
            if not isinstance(dt, (int, float)) or dt != dt or dt < 0:
                dt = 0.0
            delta = (target - current + 180) % 360 - 180
            step = max(-360 * dt, min(360 * dt, delta))
            return (current + step + 180) % 360 - 180
        self.assertEqual(0.0, yaw_step(0.0, 90.0, float("nan")))
        self.assertEqual(0.0, yaw_step(0.0, 90.0, -1.0))
        self.assertAlmostEqual(6.0, yaw_step(0.0, 90.0, 1 / 60), places=6)
        self.assertEqual(735, len(self.runner_lines))
        report = self.report()
        for needle in ("turn", "dt", "NaN", "yaw"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 05
    def test_round05_runner_tick_rejects_nan_and_negative_dt(self) -> None:
        tick = self.section(self.runner_code, "function MovePoseRunner.tick", "function MovePoseRunner.clearTracks")
        self.assertIn("local humanoid = runner.humanoid; if type(dt) ~= \"number\" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end", tick)
        def raw_speed(magnitude: float, dt: float) -> float:
            if not isinstance(dt, (int, float)) or dt != dt or dt < 0:
                dt = 0.0
            return magnitude / max(dt, 1 / 240)
        self.assertTrue(math.isfinite(raw_speed(0.3, float("nan"))))
        self.assertTrue(math.isfinite(raw_speed(0.3, -1.0)))
        self.assertAlmostEqual(18.0, raw_speed(0.3, 1 / 60), places=6)
        self.assertEqual(735, len(self.runner_lines))
        report = self.report()
        for needle in ("tick", "dt", "NaN", "speed"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 06
    def test_round06_runner_tick_nan_position_and_velocity(self) -> None:
        tick = self.section(self.runner_code, "function MovePoseRunner.tick", "function MovePoseRunner.clearTracks")
        self.assertIn("local teleported = raw > 60 or raw ~= raw or raw == math.huge", tick)
        self.assertIn("then here = runner.lastPos or Vector3.zero end", tick)
        self.assertIn("then vel = Vector3.zero end", tick)
        self.assertIn("if bodySpeed ~= bodySpeed or bodySpeed == math.huge then bodySpeed = 0 end", tick)
        self.assertIn("if runner.speedRaw ~= runner.speedRaw or math.abs(runner.speedRaw) == math.huge then runner.speedRaw = 0 end", tick)
        self.assertNotIn("local teleported = raw > 60\n", tick)
        def finite_pos(c: float, last: float = 5.0) -> float:
            if c != c or math.isinf(c):
                return last
            return c
        self.assertEqual(5.0, finite_pos(float("nan"), 5.0))
        self.assertEqual(5.0, finite_pos(float("inf"), 5.0))
        def teleported(raw: float) -> bool:
            return not math.isfinite(raw) or raw > 60
        self.assertTrue(teleported(float("nan")))
        self.assertTrue(teleported(float("inf")))
        self.assertFalse(teleported(18.0))
        report = self.report()
        for needle in ("NaN", "position", "velocity", "teleport"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 07
    def test_round07_runner_tick_nan_health_dead_guard(self) -> None:
        tick = self.section(self.runner_code, "function MovePoseRunner.tick", "function MovePoseRunner.clearTracks")
        self.assertIn("not (type(humanoid.Health) == \"number\" and humanoid.Health > 0)", tick)
        self.assertNotIn("humanoid.Health <= 0", tick)
        def dead(health) -> bool:
            return not (isinstance(health, (int, float)) and health > 0)
        self.assertTrue(dead(float("nan")))
        self.assertTrue(dead(None))
        self.assertTrue(dead(0))
        self.assertFalse(dead(100))
        # Old `health <= 0` was false for NaN, so a NaN body kept the runner alive.
        self.assertFalse(float("nan") <= 0)
        report = self.report()
        for needle in ("health", "NaN", "dead"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 08
    def test_round08_runner_tick_ragdoll_seat_pause_and_fov_base(self) -> None:
        self.baseline_ok()
        tick = self.section(self.runner_code, "function MovePoseRunner.tick", "function MovePoseRunner.clearTracks")
        self.assertIn("if humanoid.Sit == true or humanoid.PlatformStand == true then", tick)
        self.assertIn("runner.lastPos = root.Position", tick)
        self.assertIn("local align = runner[\"turn\" .. \"Align\"]", tick)
        self.assertIn("align.Enabled = false", tick)
        self.assertIn("align.Enabled = true", tick)
        self.assertIn("pauseCam.FieldOfView = MovePose.FOV.base", tick)
        self.assertIn("local pauseChar, pauseState = runner.character, runner.state; publish(pauseChar, pauseState); return 0 end", tick)
        self.assertIn("MovePoseRunner.fov = MovePose.FOV.base; MovePoseRunner.fovKick = 0", tick)
        def paused(sit, platform) -> bool:
            return sit is True or platform is True
        self.assertTrue(paused(True, False))
        self.assertTrue(paused(False, True))
        self.assertFalse(paused(False, False))
        # On pause the camera returns to base 70; on resume the align is enabled again.
        base = 70
        cam = 78
        if paused(False, True):
            cam = base
        self.assertEqual(70, cam)
        align_enabled = True
        if paused(True, False):
            align_enabled = False
        if not paused(False, False):
            align_enabled = True
        self.assertTrue(align_enabled)
        self.assertEqual(735, len(self.runner_lines))
        report = self.report()
        for needle in ("ragdoll", "PlatformStand", "FOV", "pause"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 09
    def test_round09_runner_attach_refuses_dead_or_nan_health(self) -> None:
        attach = self.section(self.runner_code, "function MovePoseRunner.attach", "function MovePoseRunner.detach")
        self.assertIn("dead Humanoid", attach)
        self.assertIn("no Humanoid", attach)
        self.assertIn("no HumanoidRootPart", attach)
        self.assertIn("type(humanoid.Health) == \"number\" and (not (humanoid.Health > 0) or math.abs(humanoid.Health) == math.huge)", attach)
        def refuse(health):
            if health is None:
                return "no Humanoid"
            if isinstance(health, (int, float)) and not health > 0:
                return "dead Humanoid"
            return None
        self.assertEqual("dead Humanoid", refuse(float("nan")))
        self.assertEqual("dead Humanoid", refuse(0))
        self.assertEqual("no Humanoid", refuse(None))
        self.assertIsNone(refuse(100))
        self.assertEqual(735, len(self.runner_lines))
        report = self.report()
        for needle in ("attach", "dead", "NaN", "refuse"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 10
    def test_round10_runner_local_sprint_input_only_for_local_character(self) -> None:
        tick = self.section(self.runner_code, "function MovePoseRunner.tick", "function MovePoseRunner.clearTracks")
        self.assertIn("Players.LocalPlayer.Character == runner.character and Players.LocalPlayer:GetAttribute(\"HG_Sprint\") == true", tick)
        self.assertNotIn("sprintInput = sprinting or (Players.LocalPlayer ~= nil and Players.LocalPlayer:GetAttribute(\"HG_Sprint\") == true)", tick)
        def sprint_input(sprinting: bool, is_local: bool, attr: bool) -> bool:
            return sprinting or (is_local and attr)
        self.assertTrue(sprint_input(False, True, True))
        self.assertFalse(sprint_input(False, False, True))
        self.assertFalse(sprint_input(False, True, False))
        self.assertEqual(735, len(self.runner_lines))
        report = self.report()
        for needle in ("local", "remote", "sprint", "HG_Sprint"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 11
    def test_round11_movepose_gait_axis_proof_helpers_reject_nan(self) -> None:
        self.baseline_ok()
        checks = (
            "if not speed or speed ~= speed or math.abs(speed) == math.huge or speed <= walk then",
            "elapsed = tonumber(elapsed) or 0; if elapsed ~= elapsed or elapsed <= 0 or elapsed >= cfg.seconds then",
            "local s = tonumber(speed) or 0; if s ~= s or math.abs(s) == math.huge then s = 0 end",
            "local p = tonumber(q) or 0; if p ~= p or math.abs(p) == math.huge then p = 0 end; p = p % 1",
            "local lifted = math.sin(math.pi * k); if lifted ~= lifted then lifted = 0 end",
            "local offsetNow = tonumber(offset) or 0; if offsetNow ~= offsetNow or math.abs(offsetNow) == math.huge then offsetNow = 0 end; local k = math.clamp(offsetNow / reach, -1, 1)",
            "local f = tonumber(along) or 0; if f ~= f or math.abs(f) == math.huge then f = 0 end",
            "local r = tonumber(lateral) or 0; if r ~= r or math.abs(r) == math.huge then r = 0 end",
            "local r0 = tonumber(right) or 0; if r0 ~= r0 or math.abs(r0) == math.huge then r0 = 0 end",
            "local f0 = tonumber(forward) or 1; if f0 ~= f0 or math.abs(f0) == math.huge then f0 = 1 end",
            "local targetR = tonumber(targetRight) or 0; if targetR ~= targetR or math.abs(targetR) == math.huge then targetR = 0 end",
            "local targetF = tonumber(targetForward) or 1; if targetF ~= targetF or math.abs(targetF) == math.huge then targetF = 1 end",
            "local hasAlong = tonumber(along) or 0; if hasAlong ~= hasAlong or math.abs(hasAlong) == math.huge then hasAlong = 0 end",
            "local mag = tonumber(magnitude) or 0; if mag ~= mag or math.abs(mag) == math.huge then mag = 0 end",
            "local liftedNow = tonumber(lifted) or 0; if liftedNow ~= liftedNow or math.abs(liftedNow) == math.huge then liftedNow = 0 end; local degrees = MovePose.hipFor(offset) + MovePose.GAIT.lift * liftedNow",
            "local axR = tonumber(axisRight) or 0; if axR ~= axR or math.abs(axR) == math.huge then axR = 0 end",
            "local axF = tonumber(axisForward) or 1; if axF ~= axF or math.abs(axF) == math.huge then axF = 1 end",
            "local factor = tonumber(scale) or 10; if factor ~= factor or math.abs(factor) == math.huge or factor <= 0 then factor = 10 end; local scaled = (tonumber(value) or 0) * factor; if scaled ~= scaled or math.abs(scaled) == math.huge then scaled = 0 end",
        )
        for needle in checks:
            self.assertIn(needle, self.pose_code)
        def finite(v, fallback=0.0):
            n = v if isinstance(v, (int, float)) else fallback
            if n != n or abs(n) == float("inf"):
                return fallback
            return n
        self.assertEqual(0.0, finite(float("nan")))
        self.assertEqual(1.0, finite(float("inf"), 1.0))
        # Old strideFor(NaN) returned NaN, footAt(NaN) returned NaN and roundProof(NaN) returned NaN.
        self.assertTrue(math.isnan(float("nan") * 10))
        guarded = [i for i, line in enumerate(self.pose_lines, 1) if TURN_GUARD.search(line)]
        self.assertEqual([35, 115, 143, 149, 193, 196], guarded)
        report = self.report()
        for needle in ("stride", "foot", "axis", "roundProof", "NaN"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 12
    def test_round12_stride_dead_nan_and_ragdoll_restore(self) -> None:
        frame = self.section(self.stride_code, "local function frame(dt)", "local function pinHips")
        self.assertIn("not (type(humanoid.Health) == \"number\" and humanoid.Health > 0) or humanoid.Sit == true or humanoid.PlatformStand == true", frame)
        self.assertNotIn("humanoid.Health <= 0", frame)
        def must_restore(health, sit=False, platform=False, parent=True) -> bool:
            dead = not (isinstance(health, (int, float)) and health > 0)
            return (not parent) or dead or sit is True or platform is True
        self.assertTrue(must_restore(float("nan")))
        self.assertTrue(must_restore(100, sit=True))
        self.assertTrue(must_restore(100, platform=True))
        self.assertFalse(must_restore(100))
        # Old `health <= 0` was false for NaN and ignored seated/PlatformStand bodies.
        self.assertFalse(float("nan") <= 0)
        report = self.report()
        for needle in ("stride", "dead", "ragdoll", "NaN"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 13
    def test_round13_stride_stance_allows_steps_aside_for_vault(self) -> None:
        allows = self.section(self.stride_code, "local function stanceAllows", "local function writeLeg")
        self.assertIn("player:GetAttribute(\"HG_Vault\") == true or character:GetAttribute(\"HG_Vault\") == true", allows)
        self.assertIn("HG_Climb", allows)
        def allows(vault: bool, climb: bool, stance: str) -> bool:
            if stance != "stand":
                return False
            if climb:
                return False
            if vault:
                return False
            return True
        self.assertFalse(allows(True, False, "stand"))
        self.assertTrue(allows(False, False, "stand"))
        self.assertFalse(allows(False, True, "stand"))
        self.assertIn("if not stanceAllows(character)", self.stride_code)
        self.assertLess(self.stride_code.index("if not stanceAllows(character)"),
                        self.stride_code.index("state = capture(character)"))
        report = self.report()
        self.assertIn("vault", report)
        self.assertIn("stride", report)
        self.assertIn("stanceallows", report.lower())

    # ------------------------------------------------------------------ round 14
    def test_round14_stride_nan_root_dt_and_look_guard(self) -> None:
        frame = self.section(self.stride_code, "local function frame(dt)", "local function pinHips")
        self.assertIn("if type(dt) ~= \"number\" or dt ~= dt or dt < 0 then dt = 1 / 60 end", frame)
        self.assertIn("local step = math.max(dt, 1 / 240)", frame)
        self.assertIn("state.lastPos = nil", frame)
        self.assertIn("restore(state, true)", frame[:frame.index("local last = state.lastPos or here")])
        self.assertIn("flatLook.Magnitude ~= flatLook.Magnitude or", frame)
        self.assertIn("math.abs(here.X) == math.huge", frame)
        self.assertIn("math.abs(look.X) == math.huge", frame)
        def safe_dt(dt: float) -> float:
            if dt != dt or dt < 0:
                return 1 / 60
            return dt
        self.assertAlmostEqual(1 / 60, safe_dt(float("nan")), places=9)
        self.assertGreaterEqual(max(safe_dt(float("nan")), 1 / 240), 1 / 240)
        def finite_vec(x: float) -> bool:
            return not (x != x or abs(x) == float("inf"))
        self.assertFalse(finite_vec(float("nan")))
        self.assertFalse(finite_vec(float("inf")))
        self.assertTrue(finite_vec(1.0))
        report = self.report()
        for needle in ("root", "dt", "look", "NaN"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 15
    def test_round15_player_moves_step_sprint_stops_on_dead_or_nan_health(self) -> None:
        step = self.section(self.moves_code, "local function stepSprint(dt)", "local function press(on)")
        self.assertIn("if not hum or not hum.Parent or (type(hum.Health) == \"number\" and not (hum.Health > 0)) or hum.Sit == true or hum.PlatformStand == true then", step)
        self.assertIn("player:SetAttribute(\"HG_Sprint\", false)", step)
        self.assertIn("player:SetAttribute(\"HG_SprintBurst\", 0)", step)
        self.assertIn("local want = wantsSprint and staminaSprint", step)
        self.assertIn("local speed = WALK_SPEED", step)
        self.assertNotIn("if stamina.exhausted then", step)
        self.assertEqual(1, self.moves_code.count("hum.WalkSpeed ="))
        def blocked(health, sit=False, platform=False, parent=True) -> bool:
            dead = isinstance(health, (int, float)) and not health > 0
            return (not parent) or dead or sit is True or platform is True
        self.assertTrue(blocked(float("nan")))
        self.assertTrue(blocked(100, sit=True))
        self.assertTrue(blocked(100, platform=True))
        self.assertFalse(blocked(100))
        report = self.report()
        for needle in ("stepSprint", "dead", "HG_Sprint", "NaN"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 16
    def test_round16_player_moves_character_removing_clears_sprint_and_burst(self) -> None:
        removing = self.section(self.moves_code, "player.CharacterRemoving:Connect(function()", "if player.Character then")
        for needle in (
            "requested = false",
            "active = false",
            "burstLeft = 0",
            "lastSprint = false",
            "lastBurst = 0",
            "player:SetAttribute(\"HG_Sprint\", false)",
            "player:SetAttribute(\"HG_SprintBurst\", 0)",
        ):
            self.assertIn(needle, removing)
        self.assertIn("Parkour.clear(parkour)", removing)
        # Old handler cleared parkour only, leaving requested/active/HG_Sprint/HG_SprintBurst stale.
        old = "Parkour.clear(parkour)\n\tparkourClimb = nil\n\tparkourVault = nil\n\tparkourJump = false\n\tprobeParams = nil\n\tprobeParamsChar = nil\n\twallProbeCache = nil\n\twallProbeAt = 0\nend)"
        self.assertNotIn(old, self.moves_code)
        def cleared() -> dict:
            return {"requested": False, "active": False, "burstLeft": 0, "sprint": False, "burst": 0}
        self.assertFalse(cleared()["requested"])
        self.assertEqual(0, cleared()["burst"])
        report = self.report()
        for needle in ("CharacterRemoving", "respawn", "burst", "HG_Sprint"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 17
    def test_round17_sprint_wind_stale_owner_publish_and_dead_ragdoll_stop(self) -> None:
        ev = self.section(self.wind_code, "local function evaluate()", "player:GetAttributeChangedSignal(\"HG_SprintBurst\")")
        self.assertIn("if host and owner and (owner ~= character or not host.Parent) then", ev)
        stale = ev[ev.index("if host and owner and (owner ~= character or not host.Parent) then"):ev.index("local now = os.clock()")]
        self.assertIn("clearHost()", stale)
        self.assertIn("publish()", stale)
        self.assertIn("local hum = character:FindFirstChildOfClass(\"Humanoid\")", ev)
        self.assertIn("not (type(hum.Health) == \"number\" and hum.Health > 0) or hum.Sit == true or hum.PlatformStand == true", ev)
        self.assertIn("hum.Died:Connect(evaluate)", self.wind_code)
        self.assertIn("deathConn:Disconnect()", self.wind_code)
        clear = self.section(self.wind_code, "local function clearHost()", "local function buildHost")
        self.assertIn("followConn:Disconnect()", clear)
        self.assertIn("followConn = nil", clear)
        self.assertIn("deathConn:Disconnect()", clear)
        self.assertEqual(1, len(re.findall(r"RunService\.Heartbeat:Connect", self.wind_code)))
        self.assertIn("followConn = RunService.Heartbeat:Connect(follow)", self.wind_code)
        def wind_on(health, sit=False, platform=False, active=True) -> bool:
            dead = isinstance(health, (int, float)) and not health > 0
            if dead or sit is True or platform is True:
                return False
            return active
        self.assertFalse(wind_on(float("nan")))
        self.assertFalse(wind_on(100, sit=True))
        self.assertFalse(wind_on(100, platform=True))
        self.assertTrue(wind_on(100))
        report = self.report()
        for needle in ("SprintWind", "dead", "ragdoll", "publish"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 18
    def test_round18_feel_stance_footdust_dead_nan_ragdoll_and_nan_dt(self) -> None:
        feel_guard = "if type(humanoid.Health) ~= \"number\" or humanoid.Health ~= humanoid.Health or humanoid.Sit == true or humanoid.PlatformStand == true then"
        self.assertIn(feel_guard, self.feel_code)
        self.assertIn("if humanoid.Health <= 0 then", self.feel_code)
        arm = self.section(self.feel_code, "local function armFrame(dt)", "RunService:BindToRenderStep")
        self.assertIn("forgetCharacter()", arm[arm.index(feel_guard):])
        stance_guard = "if not humanoid or not humanoid.Parent or (type(humanoid.Health) ~= \"number\" or humanoid.Health ~= humanoid.Health or humanoid.Health <= 0) or humanoid.Sit == true or humanoid.PlatformStand == true then"
        self.assertIn(stance_guard, self.stance_code)
        stance_frame = self.section(self.stance_code, "local function frame(_dt)", "player.CharacterRemoving")
        dead = stance_frame.index("humanoid.Health <= 0")
        self.assertLess(dead, stance_frame.index("restorePose(state)", dead))
        self.assertLess(dead, stance_frame.index('publish(state, "stand")', dead))
        dust_dead = "if type(humanoid.Health) ~= \"number\" or humanoid.Health ~= humanoid.Health or humanoid.Sit == true or humanoid.PlatformStand == true then"
        self.assertIn(dust_dead, self.dust_code)
        self.assertIn("if humanoid.Health <= 0 then", self.dust_code)
        dust_step = self.section(self.dust_code, "local function step(dt: number): ()", "local running = false")
        self.assertIn("if type(dt) ~= \"number\" or dt ~= dt or dt < 0 then dt = 0 end; updateChunks(dt)", dust_step)
        dead_block = dust_step[dust_step.index("if humanoid.Health <= 0 then"):]
        self.assertIn("state.phase = 0", dead_block)
        self.assertIn("stopStepSounds()", dead_block)
        def blocked(health, sit=False, platform=False) -> bool:
            bad_health = not isinstance(health, (int, float)) or health != health or health <= 0
            return bad_health or sit is True or platform is True
        self.assertTrue(blocked(float("nan")))
        self.assertTrue(blocked(None))
        self.assertTrue(blocked(100, platform=True))
        self.assertFalse(blocked(100))
        def safe_dt(dt):
            return 0 if not isinstance(dt, (int, float)) or dt != dt or dt < 0 else dt
        self.assertEqual(0, safe_dt(float("nan")))
        report = self.report()
        for needle in ("MoveFeel", "StancePoseRunner", "FootDust", "dead", "ragdoll", "NaN", "phase"):
            self.assertIn(needle, report)

    # ------------------------------------------------------------------ round 19
    def test_round19_docs_feed_queue_count_mirror_and_stale_pass14_pin(self) -> None:
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        match = re.search(r"# (\d+) tests, stdlib only", readme)
        self.assertIsNotNone(match)
        count = int(match.group(1))
        self.assertGreaterEqual(count, 3016)
        report = self.report()
        # Historical pass 16 report count 3079; current count is checked by the live mirror tests.
        for needle in ("full suite", "maintain.py", "3079", "309", "outside", "test_movement_pass14", "3016"):
            self.assertIn(needle, report)
        self.assertIn("pass 16", (ROOT / "docs" / "MOVE-POSE.md").read_text(encoding="utf-8").lower())
        feed = json.loads((ROOT / "projects" / "hidden-gems" / "progress.json").read_text(encoding="utf-8"))
        titles = [row.get("title", "") for row in feed.get("features", [])]
        self.assertTrue(any("Movement audit pass 16" in title for title in titles))
        feature = next(row for row in feed["features"] if "Movement audit pass 16" in row.get("title", ""))
        for needle in ("TEST ONLY", "no Studio Play", "NaN", "ragdoll", "735", "8231eeb9", "SprintWind", "pass 14"):
            self.assertIn(needle, feature["detail"])
        note = next((row for row in feed.get("not_proven", []) if "Movement audit pass 16" in row), None)
        self.assertIsNotNone(note)
        for needle in ("TEST ONLY", "no Studio Play", "NaN", "ragdoll", "735", "8231eeb9", "Play frames"):
            self.assertIn(needle, note)
        self.assertIn("Movement audit pass 16", (ROOT / "plans" / "QUEUE-REPO.md").read_text(encoding="utf-8"))
        board = (ROOT / "BOARD-BUFFY.md").read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; movement audit pass 16", board.lower())
        for needle in ("BOARD-BUFFY.md", "post_heading.py", "claim holds;"):
            self.assertIn(needle, report)
        pass14 = (ROOT / "scripts" / "test" / "test_movement_pass14.py").read_text(encoding="utf-8")
        self.assertNotIn("self.assertIn(str(count), report)", pass14)

    # ------------------------------------------------------------------ round 20
    def test_round20_close_out_20_rounds_ledger_board_and_play_debt(self) -> None:
        self.baseline_ok()
        text = self.report()
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", text, re.M))
        self.assertEqual([f"{i:02d}" for i in range(1, 21)], [m.group(1) for m in rounds])
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label, block, f"round {match.group(1)} misses {label}")
        for needle in ("BASELINE OK", "735", "535/536", "193/194", "8231eeb9", "BACKWARD_DOT", "30-35", "18-20",
                       "TEST ONLY", "no Studio Play", "full suite", "309", "outside", "Play", "R6", "C0",
                       "Right Shoulder.Transform", "NaN", "ragdoll", "alpha", "stride", "SprintWind", "pickaxe",
                       "vault", "respawn", "detach", "FOV", "phase"):
            self.assertIn(needle, text)
        ledger = LEDGER.read_text(encoding="utf-8")
        rows = re.findall(r"^\| movement pass 16 \| ([0-9a-z]+) \|", ledger, re.M)
        for number in range(1, 21):
            self.assertIn(str(number), rows)
        self.assertIn("8b", rows)
        self.assertIn("13b", rows)
        self.assertGreaterEqual(len(rows), 22)
        board = (ROOT / "BOARD-BUFFY.md").read_text(encoding="utf-8")
        self.assertIn("claim holds; movement audit pass 16", board.lower())
        test_text = Path(__file__).read_text(encoding="utf-8")
        self.assertEqual(20, len(re.findall(r"^    def test_round\d{2}_", test_text, re.M)))


if __name__ == "__main__":
    unittest.main()
