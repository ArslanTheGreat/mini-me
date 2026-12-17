"""Movement audit pass 19 (repo side, R6, TEST ONLY): 20-round all-movement guards.

Fresh faults audited in the movement lane after pass 18: Parkour.clear and step state
sanitizing, climb grounded gate, slide jump cooldown, roll fall speed, wall-run guard,
PlayerMoves slide/roll/dash/wall-run/boost wiring, Locomotion parkour labels, isGrounded
non-ground states, pause pose reset, turn non-finite inputs, MovePose.leanFor infinity,
stance step-aside, Landing non-finite speed/health, walkReverse track speed and vault arc
sanitizing. No Studio work, no save, no publish: every round stays TEST ONLY.
"""

from __future__ import annotations

import math
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"
PARKOUR = SRC / "shared" / "Parkour.luau"
MAP_PARKOUR = MAP / "Shared" / "Parkour.luau"
MOVES = SRC / "client" / "PlayerMoves.luau"
MAP_MOVES = MAP / "Client" / "PlayerMoves.luau"
LOCO = SRC / "client" / "Locomotion.luau"
MAP_LOCO = MAP / "Client" / "Locomotion.luau"
RUNNER = SRC / "client" / "MovePoseRunner.luau"
MAP_RUNNER = MAP / "Client" / "MovePoseRunner.luau"
POSE = SRC / "shared" / "MovePose.luau"
MAP_POSE = MAP / "Shared" / "MovePose.luau"
STANCE = SRC / "client" / "StancePoseRunner.luau"
MAP_STANCE = MAP / "Client" / "StancePoseRunner.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
MAP_STRIDE = MAP / "Client" / "MoveStride.luau"
LANDING = SRC / "shared" / "Landing.luau"
MAP_LANDING = MAP / "Shared" / "Landing.luau"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS19.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
BOARD = ROOT / "BOARD-BUFFY.md"
HANDOFF = ROOT / "docs" / "BUCK-HANDOFF.md"
WHERE = ROOT / "docs" / "WHERE-WE-ARE.md"
TURN_GUARD = re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip("superseded by the v794 movement baseline")
class MovementPass19Test(unittest.TestCase):
    def setUp(self) -> None:
        self.parkour = PARKOUR.read_text(encoding="utf-8")
        self.moves = MOVES.read_text(encoding="utf-8")
        self.loco = LOCO.read_text(encoding="utf-8")
        self.runner = RUNNER.read_text(encoding="utf-8")
        self.runner_lines = self.runner.splitlines()
        self.pose = POSE.read_text(encoding="utf-8")
        self.stance = STANCE.read_text(encoding="utf-8")
        self.stride = STRIDE.read_text(encoding="utf-8")
        self.landing = LANDING.read_text(encoding="utf-8")

    def baseline_ok(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))

    def same_map_copy(self, beta: Path, map_path: Path) -> None:
        self.assertEqual(beta.read_text(encoding="utf-8").replace("\r\n", "\n"),
                         map_path.read_text(encoding="utf-8").replace("\r\n", "\n"),
                         f"{map_path.name} map copy is stale")

    def report(self) -> str:
        return REPORT.read_text(encoding="utf-8")


    def test_round01_parkour_clear_resets_all_move_state(self) -> None:
        p = self.parkour
        for needle in ("state.uses = Parkour.CFG.dash.uses", "state.energy = 1", "state.wasGrounded = true", "state.dir = { x = 0, z = -1 }", "state.boosting = false"):
            self.assertIn(needle, p)
        self.same_map_copy(PARKOUR, MAP_PARKOUR)
        self.baseline_ok()

    def test_round02_parkour_step_sanitizes_corrupted_state(self) -> None:
        p = self.parkour
        for needle in (
            'if type(state.mode) ~= "string" or not table.find(Parkour.MODES, state.mode) then state.mode = "ground" end',
            'state.cooldown = if type(state.cooldown) == "table" then state.cooldown else {}',
            'local cd = tonumber(state.cooldown[key]) or 0; if cd ~= cd or math.abs(cd) == math.huge or cd < 0 then cd = 0 end; state.cooldown[key] = cd',
            'local uses = tonumber(state.uses) or CFG.dash.uses; if uses ~= uses or math.abs(uses) == math.huge or uses < 0 then uses = CFG.dash.uses end; state.uses = math.floor(uses)',
            'local energy = tonumber(state.energy) or 1; if energy ~= energy or math.abs(energy) == math.huge then energy = 1 end; state.energy = math.clamp(energy, 0, 1)',
            'if type(state.wasGrounded) ~= "boolean" then state.wasGrounded = true end',
            'local t = tonumber(state.t) or 0; if t ~= t or math.abs(t) == math.huge or t < 0 then t = 0 end; state.t = t',
            'local h = tonumber(state.height) or 0; if h ~= h or math.abs(h) == math.huge or h < 0 then h = 0 end; state.height = h',
            'if type(state.dir) ~= "table" then state.dir = { x = 0, z = -1 } end',
            'local dx = tonumber(state.dir.x) or 0; if dx ~= dx or math.abs(dx) == math.huge then dx = 0 end',
            'local dz = tonumber(state.dir.z) or 0; if dz ~= dz or math.abs(dz) == math.huge then dz = 0 end',
            'if type(state.boosting) ~= "boolean" then state.boosting = false end',
        ):
            self.assertIn(needle, p)
        self.same_map_copy(PARKOUR, MAP_PARKOUR)

    def test_round03_climb_start_requires_grounded(self) -> None:
        p = self.parkour
        self.assertIn('and grounded and (state.mode == "ground" or state.mode == "crouch" or state.mode == "prone")', p)
        climb = p.split("if state.ended == nil and CFG.climb.on and input.forward == true and Parkour.canClimb(input.wall)", 1)[1].split("local C = CFG.climb", 1)[0]
        self.assertNotIn('state.mode == "air"', climb)
        self.same_map_copy(PARKOUR, MAP_PARKOUR)

    def test_round04_slide_jump_sets_slide_cooldown(self) -> None:
        p = self.parkour
        block = p.split("elseif input.jump and CFG.slideJump.on then", 1)[1].split("elseif input.dive", 1)[0]
        self.assertIn("state.cooldown.slide = S.cooldown", block)
        self.assertGreaterEqual(p.count("state.cooldown.slide = S.cooldown"), 4)
        self.same_map_copy(PARKOUR, MAP_PARKOUR)

    def test_round05_roll_start_sanitizes_fall_speed_and_clears_height(self) -> None:
        p = self.parkour
        self.assertIn("local fallSpeed = tonumber(input.fallSpeed) or 0; if fallSpeed ~= fallSpeed or math.abs(fallSpeed) == math.huge then fallSpeed = 0 end", p)
        self.assertIn("fallSpeed >= CFG.roll.minFall", p)
        block = p.split('elseif CFG.roll.on and state.mode == "ground" and grounded and landed', 1)[1].split("elseif CFG.wallRun.on", 1)[0]
        self.assertIn("state.height = 0", block)
        self.same_map_copy(PARKOUR, MAP_PARKOUR)

    def test_round06_wallrun_guard_checks_distance_and_tilt(self) -> None:
        p = self.parkour
        self.assertIn("function Parkour.canWallRun(wall): boolean", p)
        self.assertIn("and Parkour.canWallRun(input.wall)", p)
        self.assertIn("or not Parkour.canWallRun(wall) then", p)
        self.assertIn("if wall.normal ~= nil and Parkour.wallTilt(wall) > 30 then", p)
        self.same_map_copy(PARKOUR, MAP_PARKOUR)

    def test_round07_playermoves_wires_slide_input_speed_and_lift(self) -> None:
        m = self.moves
        for needle in ("Enum.KeyCode.LeftControl", "local slideHeld = false", "slideHeld = true", "slideHeld = false", "slide = slideHeld and sprintReady", 'local sliding = plan.mode == "slide"', "HG_Slide", "HG_SlideHeight", "sliding", "local lift = tonumber(plan.lift) or 0"):
            self.assertIn(needle, m)
        self.same_map_copy(MOVES, MAP_MOVES)

    def test_round08_playermoves_wires_roll_input_fall_speed_and_flag(self) -> None:
        m = self.moves
        for needle in ("Enum.KeyCode.LeftAlt", "local rollHeld = false", "rollHeld = true", "rollHeld = false", "dive = rollHeld", "local parkourFallSpeed = 0", "parkourFallSpeed = math.max(parkourFallSpeed, -vy)", "fallSpeed = parkourFallSpeed", 'local rolling = plan.mode == "roll"', "HG_Roll", "rolling"):
            self.assertIn(needle, m)
        self.same_map_copy(MOVES, MAP_MOVES)

    def test_round09_playermoves_wires_dash_input_and_flag(self) -> None:
        m = self.moves
        for needle in ("Enum.KeyCode.J", "local parkourDash = false", "parkourDash = true", "local dashNow = parkourDash", "parkourDash = false", "dash = dashNow", 'local dashing = plan.mode == "dash"', "HG_Dash", "dashing"):
            self.assertIn(needle, m)
        self.same_map_copy(MOVES, MAP_MOVES)

    def test_round10_playermoves_wires_wallrun_probe_height_and_jump(self) -> None:
        m = self.moves
        for needle in ("Parkour.canWallRun(wallProbe)", 'local wallrunning = plan.mode == "wallrun"', "HG_WallRun", "wallrunning", "root.AssemblyLinearVelocity = Vector3.new(v.X, 0, v.Z)"):
            self.assertIn(needle, m)
        self.same_map_copy(MOVES, MAP_MOVES)

    def test_round11_playermoves_wires_boost_input_and_flag(self) -> None:
        p = self.parkour
        m = self.moves
        self.assertIn("boosting = state.boosting", p)
        for needle in ("Enum.KeyCode.L", "local boostHeld = false", "boostHeld = true", "boostHeld = false", "boost = boostHeld", "local boosting = plan.boosting == true", "HG_Boost", "boosting"):
            self.assertIn(needle, m)
        self.same_map_copy(PARKOUR, MAP_PARKOUR)
        self.same_map_copy(MOVES, MAP_MOVES)

    def test_round12_locomotion_pick_does_not_mislabel_parkour_as_run(self) -> None:
        l = self.loco
        self.assertIn('local mode = player:GetAttribute("HG_ParkourMode")', l)
        self.assertIn('if mode == "slide" or mode == "roll" or mode == "dash" or mode == "wallrun" or mode == "vault" or mode == "climb" or mode == "mantle" then', l)
        self.assertIn('return "walk"', l)
        self.assertIn('local sprint = (mode ~= "crouch" and mode ~= "prone") and (player:GetAttribute("HG_Sprint") == true', l)
        self.same_map_copy(LOCO, MAP_LOCO)

    def test_round13_isgrounded_excludes_non_ground_states(self) -> None:
        m = self.moves
        block = m.split("local function isGrounded(hum)", 1)[1].split("end", 1)[0]
        for state in ("Climbing", "Swimming", "Seated", "PlatformStanding", "Physics", "FallingDown"):
            self.assertIn("Enum.HumanoidStateType." + state, block)
        self.same_map_copy(MOVES, MAP_MOVES)

    def test_round14_pause_resets_all_published_pose_fields(self) -> None:
        line = self.runner_lines[444]
        for needle in ('runner.state.outDirection = "forward"', "runner.state.outStride = 0", "runner.state.outBank = 0", "runner.state.outWaist = 0", "runner.state.outArmOpen = 0", "runner.state.outTuck = 0", "runner.state.outLift = 0", "runner.state.turnBank = 0", "runner.backward = false"):
            self.assertIn(needle, line)
        self.assertEqual(735, len(self.runner_lines))
        self.baseline_ok()

    def test_round15_turn_sanitizes_nonfinite_move_and_camera_look(self) -> None:
        r = self.runner
        self.assertIn("if moveX ~= moveX or moveZ ~= moveZ or math.abs(moveX) == math.huge or math.abs(moveZ) == math.huge then moveX, moveZ, moving = 0, 0, false end", r)
        self.assertIn("if look.X ~= look.X or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Z) == math.huge then look = Vector3.new(0, 0, -1) end", r)
        self.assertEqual(735, len(self.runner_lines))
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", self.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", self.runner_lines[193].strip())
        self.assertEqual("MovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534].strip())
        self.assertEqual("MovePoseRunner.walkReverse(runner)", self.runner_lines[535].strip())
        self.baseline_ok()

    def test_round16_movepose_leanfor_rejects_infinite_speed(self) -> None:
        p = self.pose
        self.assertIn("if not speed or speed ~= speed or math.abs(speed) == math.huge or speed <= walk then", p)
        self.assertEqual([35, 115, 143, 149, 193, 196], [i for i, line in enumerate(code(p).splitlines(), 1) if TURN_GUARD.search(line)])
        self.same_map_copy(POSE, MAP_POSE)
        self.baseline_ok()

    def test_round17_stance_steps_aside_for_parkour_moves(self) -> None:
        s = self.stance
        for attr in ("HG_Vault", "HG_Slide", "HG_Roll", "HG_Dash", "HG_WallRun"):
            self.assertIn('player:GetAttribute("' + attr + '") == true or character:GetAttribute("' + attr + '") == true', s)
        st = self.stride
        for attr in ("HG_Slide", "HG_Roll", "HG_Dash", "HG_WallRun"):
            self.assertIn('player:GetAttribute("' + attr + '") == true or character:GetAttribute("' + attr + '") == true', st)
        self.same_map_copy(STANCE, MAP_STANCE)
        self.same_map_copy(STRIDE, MAP_STRIDE)

    def test_round18_landing_rejects_nonfinite_speed_and_health(self) -> None:
        l = self.landing
        for needle in (
            'local s = tonumber(speedDown) or 0; if s ~= s or math.abs(s) == math.huge then return "none" end',
            'local s = tonumber(speedDown) or 0; if s ~= s or math.abs(s) == math.huge then return 0 end',
            'local b = tonumber(before); local a = tonumber(after); if b == nil or a == nil or b ~= b or a ~= a or math.abs(b) == math.huge or math.abs(a) == math.huge then return nil end',
            'local s = tonumber(speedDown) or 0; if s ~= s or math.abs(s) == math.huge then return 0 end; return (math.abs(s) ^ 2) / (2 * 196.2)',
            'if type(vy) == "number" and vy == vy and math.abs(vy) ~= math.huge and vy < 0 then',
        ):
            self.assertIn(needle, l)
        self.same_map_copy(LANDING, MAP_LANDING)

    def test_round19_walkreverse_sanitizes_nonfinite_track_speed(self) -> None:
        r = self.runner
        self.assertIn("local speed = tonumber(track.Speed) or 0; if speed ~= speed or math.abs(speed) == math.huge then speed = 0 end", r)
        self.assertEqual(735, len(self.runner_lines))
        self.baseline_ok()

    def test_round20_vault_arc_sanitizes_and_close_out(self) -> None:
        m = self.moves
        for needle in ("local vaultHeight = tonumber(parkourVault.height) or Parkour.CFG.vault.rise", "local vaultSpeed = tonumber(parkourVault.speed) or Parkour.CFG.vault.speed", "local vaultDirX = tonumber(parkourVault.dir.x) or 0", "local vaultDirZ = tonumber(parkourVault.dir.z) or -1", "local vaultBaseY = tonumber(parkourVault.baseY) or root.Position.Y"):
            self.assertIn(needle, m)
        self.assertIn("(input.slide == true or input.sprint == true)", self.parkour)
        self.same_map_copy(MOVES, MAP_MOVES)
        self.same_map_copy(PARKOUR, MAP_PARKOUR)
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
        self.assertGreaterEqual(count, 3229)
        self.assertEqual(1, len(re.findall(r"^# \d+ tests, stdlib only", readme, re.M)))
        self.assertIn("3309", text)
        for needle in ("closed on the repo side", "TEST ONLY", "no Studio Play", "Play frames", "BASELINE OK", "735", "535/536", "193/194", "8231eeb9", "BACKWARD_DOT", "30-35", "18-20", "R6", "C0", "Right Shoulder.Transform", "NaN", "MovePose map copy", "MoveClip", "test_hl_lm_parity", "test_every_push_posts", "test_standing_rules", "HudLayout.luau", "outside", "full suite", "docs/BUCK-HANDOFF.md", "docs/WHERE-WE-ARE.md"):
            self.assertIn(needle, text)
        ledger = LEDGER.read_text(encoding="utf-8")
        rows = re.findall(r"^\| movement pass 19 \| ([0-9a-z]+) \|", ledger, re.M)
        for number in range(1, 21):
            self.assertTrue(f"{number:02d}" in rows or str(number) in rows, f"missing ledger row {number}")
        self.assertGreaterEqual(len(rows), 20)
        board = BOARD.read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; movement audit pass 19", board.lower())
        handoff = HANDOFF.read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 19", handoff)
        self.assertIn("closed", handoff.lower())
        self.assertIn("Central", handoff)
        where = WHERE.read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 19", where)
        self.assertIn("closed", where.lower())
        test_text = Path(__file__).read_text(encoding="utf-8")
        self.assertEqual(20, len(re.findall(r"^    def test_round\d{2}_", test_text, re.M)))
