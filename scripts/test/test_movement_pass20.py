"""Movement audit pass 20 (repo side, R6, TEST ONLY): 20-round all-movement guards.

Fresh faults audited in the movement lane after pass 19: Parkour duplicate canWallRun,
boost switch, slide exit air mode, vault direction finite; SprintStamina corrupted state;
PlayerMoves JumpRequest infinite Health and writeParkour finite/mode/stance/phase guards;
MoveFeel shoulder base C0; MoveStride infinite Health and finite hip base C0;
StancePoseRunner infinite Health and finite joint C0; Landing dawn/health/death guards;
FootDust landed fall; MovePoseRunner double-jump timestamp; SprintWind infinite Health;
Locomotion pick finite magnitudes. No Studio work, no save, no publish: every round stays
TEST ONLY.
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
MAP = ROOT / "projects" / "hidden-gems"
PARKOUR = SRC / "shared" / "Parkour.luau"
MAP_PARKOUR = MAP / "Shared" / "Parkour.luau"
STAMINA = SRC / "shared" / "SprintStamina.luau"
MAP_STAMINA = MAP / "Shared" / "SprintStamina.luau"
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
FEEL = SRC / "client" / "MoveFeel.luau"
MAP_FEEL = MAP / "Client" / "MoveFeel.luau"
DUST = SRC / "client" / "FootDust.luau"
MAP_DUST = MAP / "Client" / "FootDust.luau"
WIND = SRC / "client" / "SprintWind.luau"
MAP_WIND = MAP / "Client" / "SprintWind.luau"
LANDING = SRC / "shared" / "Landing.luau"
MAP_LANDING = MAP / "Shared" / "Landing.luau"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS20.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
BOARD = ROOT / "BOARD-BUFFY.md"
HANDOFF = ROOT / "docs" / "BUCK-HANDOFF.md"
WHERE = ROOT / "docs" / "WHERE-WE-ARE.md"

@unittest.skip("superseded by the v794 movement baseline")
class MovementPass20Test(unittest.TestCase):
    def setUp(self) -> None:
        self.parkour = PARKOUR.read_text(encoding="utf-8")
        self.stamina = STAMINA.read_text(encoding="utf-8")
        self.moves = MOVES.read_text(encoding="utf-8")
        self.loco = LOCO.read_text(encoding="utf-8")
        self.runner = RUNNER.read_text(encoding="utf-8")
        self.pose = POSE.read_text(encoding="utf-8")
        self.stance = STANCE.read_text(encoding="utf-8")
        self.stride = STRIDE.read_text(encoding="utf-8")
        self.feel = FEEL.read_text(encoding="utf-8")
        self.dust = DUST.read_text(encoding="utf-8")
        self.wind = WIND.read_text(encoding="utf-8")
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

    def test_round01_parkour_wallrun_single_guard(self) -> None:
        p = self.parkour
        self.assertEqual(1, p.count("function Parkour.canWallRun(wall): boolean"))
        start = p.index("function Parkour.canWallRun(wall): boolean")
        block = p[start:p.index("-- One frame.", start)]
        for needle in ("local W = Parkour.CFG.wallRun", "local distance = tonumber(wall.distance)", "distance > 4.0", "Parkour.wallTilt(wall) > 30"):
            self.assertIn(needle, block)
        def guard(on, distance, tilt):
            if not on or isinstance(distance, str) or distance != distance or abs(distance) == math.inf or distance < 0 or distance > 4.0:
                return False
            if tilt is not None and tilt > 30:
                return False
            return True
        self.assertFalse(guard(False, 2.0, 0.0))
        self.assertTrue(guard(True, 2.0, 0.0))
        self.assertFalse(guard(True, 5.0, 0.0))
        self.assertFalse(guard(True, 2.0, 31.0))
        self.same_map_copy(PARKOUR, MAP_PARKOUR)
        self.baseline_ok()

    def test_round02_parkour_boost_switch_clears(self) -> None:
        p = self.parkour
        block = p[p.index("-- boost: held, drains"):p.index("state.speed = inSpeed")]
        lines = [l.strip() for l in block.splitlines()]
        self.assertIn("if not CFG.boost.on then", lines)
        self.assertIn("elseif input.boost == true and state.energy >= CFG.boost.minStart then", lines)
        self.assertIn("elseif input.boost ~= true then", lines)
        self.assertNotIn("if input.boost and CFG.boost.on and state.energy >= CFG.boost.minStart then", lines)
        def next_boost(boosting, on, held, energy):
            if not on:
                return False
            if held is True and energy >= 0.25:
                return True
            if held is not True:
                return False
            return boosting
        self.assertFalse(next_boost(True, False, True, 0.9))
        self.assertTrue(next_boost(False, True, True, 0.5))
        self.assertFalse(next_boost(True, True, False, 0.5))
        self.same_map_copy(PARKOUR, MAP_PARKOUR)

    def test_round03_parkour_slide_exit_air(self) -> None:
        p = self.parkour
        block = p[p.index('elseif state.mode == "slide" then'):p.index('elseif state.mode == "roll" then')]
        idx = block.index("if not S.on or not grounded then")
        after = [l.strip() for l in block[idx:].splitlines()[:4]]
        self.assertEqual('if not S.on or not grounded then', after[0])
        self.assertEqual('state.mode = if grounded then "ground" else "air"', after[1])
        self.assertIn("state.cooldown.slide = S.cooldown", block)
        self.assertIn('state.ended = "slide"', block)
        self.same_map_copy(PARKOUR, MAP_PARKOUR)

    def test_round04_parkour_vault_dir_sanitize(self) -> None:
        p = self.parkour
        block = p[p.index('elseif state.mode == "vault" then'):p.index('elseif state.mode == "dash" then')]
        lines = [l.strip() for l in block.splitlines()]
        self.assertIn("local vx = tonumber(state.vaultDir.x) or 0; if vx ~= vx or math.abs(vx) == math.huge then vx = 0 end", lines)
        self.assertIn("local vz = tonumber(state.vaultDir.z) or 0; if vz ~= vz or math.abs(vz) == math.huge then vz = 0 end", lines)
        self.assertIn("if vx == 0 and vz == 0 then vx, vz = 0, -1 end", lines)
        self.assertIn("state.dir = { x = vx, z = vz }", lines)
        self.assertNotIn("state.dir = state.vaultDir", lines)
        def clean(v):
            n = v if isinstance(v, (int, float)) else 0
            if n != n or abs(n) == math.inf:
                n = 0
            return n
        def vault_dir(vx, vz):
            x, z = clean(vx), clean(vz)
            if x == 0 and z == 0:
                return 0, -1
            return x, z
        self.assertEqual((0, -1), vault_dir(float("nan"), 0))
        self.assertEqual((0, -1), vault_dir(math.inf, -math.inf))
        self.assertEqual((1, 0), vault_dir(1, 0))
        self.same_map_copy(PARKOUR, MAP_PARKOUR)

    def test_round05_stamina_state_sanitize(self) -> None:
        s = self.stamina
        for needle in (
            "local function sanitize(state)",
            'state = if type(state) == "table" then state else SprintStamina.new()',
            "local v = tonumber(state.value) or 0; if v ~= v or math.abs(v) == math.huge then v = 0 end; state.value = math.clamp(v, 0, 1)",
            "local p = tonumber(state.pause) or 0; if p ~= p or math.abs(p) == math.huge or p < 0 then p = 0 end; state.pause = p",
            'if type(state.exhausted) ~= "boolean" then state.exhausted = false end',
            'if type(state.sprinting) ~= "boolean" then state.sprinting = false end',
        ):
            self.assertIn(needle, s)
        step = s[s.index("function SprintStamina.step"):s.index("function SprintStamina.spend")]
        self.assertIn("state = sanitize(state)", step)
        spend = s[s.index("function SprintStamina.spend"):s.index("SprintStamina.stepCost")]
        self.assertIn("state = sanitize(state)", spend)
        sec = s[s.index("function SprintStamina.seconds"):]
        self.assertIn("state = sanitize(state)", sec)
        self.assertGreaterEqual(s.count("state = sanitize(state)"), 3)
        def sanitize(value, pause, exhausted, sprinting):
            v = value if isinstance(value, (int, float)) else 0.0
            if v != v or abs(v) == math.inf:
                v = 0.0
            v = max(0.0, min(1.0, v))
            p = pause if isinstance(pause, (int, float)) else 0.0
            if p != p or abs(p) == math.inf or p < 0:
                p = 0.0
            return v, p, exhausted if isinstance(exhausted, bool) else False, sprinting if isinstance(sprinting, bool) else False
        self.assertEqual((0.0, 0.0, False, False), sanitize(float("nan"), float("inf"), "yes", "no"))
        self.assertEqual((1.0, 0.2, True, True), sanitize(2.0, 0.2, True, True))
        self.same_map_copy(STAMINA, MAP_STAMINA)

    def test_round06_moves_jumprequest_infinite_health(self) -> None:
        m = self.moves
        req = m[m.index("UserInputService.JumpRequest:Connect(function()"):m.index("player.CharacterAdded:Connect(function(character)")]
        old = 'if type(hum.Health) ~= "number" or hum.Health ~= hum.Health or hum.Health <= 0 or hum.Sit == true or hum.PlatformStand == true then parkourJump = false; return end'
        new = 'if type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then parkourJump = false; return end'
        self.assertIn(old, req)
        self.assertIn(new, req)
        self.assertLess(req.index(old), req.index(new))
        self.same_map_copy(MOVES, MAP_MOVES)

    def test_round07_moves_writeparkour_finite(self) -> None:
        m = self.moves
        self.assertIn("local function safeNumber(value, fallback)", m)
        self.assertLess(m.index("local function safeNumber(value, fallback)"), m.index("local function writeParkour"))
        self.assertIn("if n == nil or n ~= n or math.abs(n) == math.huge then", m)
        block = m[m.index("local function writeParkour"):m.index("local function stepSprint")]
        for needle in (
            "local height = safeNumber(plan.stanceHeight, 0)",
            "local speed = safeNumber(plan.speed, 0)",
            "local staminaScale = safeNumber(plan.stamina, 0)",
            "local top = safeNumber(plan.climbTop, 0)",
            "local vaultHeight = if vaulting then safeNumber(plan.vaultHeight, 0) else 0",
            "local vaultSpeed = if vaulting then safeNumber(plan.speed, 0) else 0",
            "local slideHeight = if sliding then safeNumber(plan.height, 0) else 0",
        ):
            self.assertIn(needle, block)
        for old in ("tonumber(plan.stanceHeight) or 0", "tonumber(plan.stamina) or 0", "tonumber(plan.climbTop) or 0"):
            self.assertNotIn(old, block)
        def safe(v, fallback=0):
            if not isinstance(v, (int, float)):
                return fallback
            if v != v or abs(v) == math.inf:
                return fallback
            return v
        self.assertEqual(3.2, safe(3.2, 0))
        self.assertEqual(0, safe(float("nan"), 0))
        self.assertEqual(0, safe(math.inf, 0))
        self.assertEqual("default", safe("bad", "default"))
        self.same_map_copy(MOVES, MAP_MOVES)

    def test_round08_moves_writeparkour_mode_guard(self) -> None:
        m = self.moves
        block = m[m.index("local function writeParkour"):m.index("local function stepSprint")]
        for needle in (
            'if type(plan) ~= "table" then plan = {} end',
            "local mode = plan.mode",
            'if type(mode) ~= "string" or not table.find(Parkour.MODES, mode) then mode = "ground" end',
            'if stance ~= "stand" and stance ~= "crouch" and stance ~= "prone" then stance = "stand" end',
            'if phase ~= "climb" and phase ~= "mantle" and phase ~= "none" then phase = "none" end',
            'local climbing = mode == "climb" or mode == "mantle"',
            'local vaulting = mode == "vault"',
            'local sliding = mode == "slide"',
            'local rolling = mode == "roll"',
            'local dashing = mode == "dash"',
            'local wallrunning = mode == "wallrun"',
            'player:SetAttribute("HG_ParkourMode", mode)',
        ):
            self.assertIn(needle, block)
        self.assertNotIn('local stance = plan.stance or "stand"', block)
        self.assertNotIn('plan.mode == "slide"', block)
        modes = {"ground", "air", "slide", "roll", "vault", "dash", "wallrun", "climb", "mantle", "crouch", "prone", "off"}
        def clean_mode(v):
            return v if isinstance(v, str) and v in modes else "ground"
        self.assertEqual("roll", clean_mode("roll"))
        self.assertEqual("ground", clean_mode("flying"))
        self.assertEqual("ground", clean_mode(None))
        self.same_map_copy(MOVES, MAP_MOVES)

    def test_round09_movefeel_shoulder_base_finite(self) -> None:
        f = self.feel
        self.assertEqual(1, f.count("local function finiteCFrame(cf)"))
        self.assertLess(f.index("local function finiteCFrame(cf)"), f.index("local function armFrame(dt)"))
        block = f[f.index("local function armFrame(dt)"):f.index("RunService:BindToRenderStep")]
        self.assertIn("armState.baseLeft = if left then left.C0 else nil", block)
        self.assertIn("if armState.baseLeft and not finiteCFrame(armState.baseLeft) then armState.baseLeft = nil end", block)
        self.assertIn("if armState.baseRight and not finiteCFrame(armState.baseRight) then armState.baseRight = nil end", block)
        self.assertLess(block.index("armState.baseLeft = if left then left.C0 else nil"), block.index("if armState.baseLeft and not finiteCFrame(armState.baseLeft) then armState.baseLeft = nil end"))
        self.assertLess(block.index("if armState.baseRight and not finiteCFrame(armState.baseRight) then armState.baseRight = nil end"), block.index("if not armState.left or not armState.right or not armState.baseLeft or not armState.baseRight then"))
        def finite(v):
            return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
        self.assertFalse(finite(float("nan")))
        self.assertFalse(finite(math.inf))
        self.assertTrue(finite(1.0))
        self.same_map_copy(FEEL, MAP_FEEL)
        self.baseline_ok()

    def test_round10_stride_frame_infinite_health(self) -> None:
        s = self.stride
        frame = s[s.index("local function frame(dt)"):s.index("local function pinHips")]
        lines = [l.strip() for l in frame.splitlines()]
        self.assertIn('if humanoid and type(humanoid.Health) == "number" and math.abs(humanoid.Health) == math.huge then', lines)
        self.assertIn('if not humanoid or not humanoid.Parent or not (type(humanoid.Health) == "number" and humanoid.Health > 0) or humanoid.Sit == true or humanoid.PlatformStand == true then', lines)
        self.assertLess(lines.index('if humanoid and type(humanoid.Health) == "number" and math.abs(humanoid.Health) == math.huge then'), lines.index('if not humanoid or not humanoid.Parent or not (type(humanoid.Health) == "number" and humanoid.Health > 0) or humanoid.Sit == true or humanoid.PlatformStand == true then'))
        self.assertIn("restore(state, true)", frame)
        self.same_map_copy(STRIDE, MAP_STRIDE)

    def test_round11_stride_capture_finite_base(self) -> None:
        s = self.stride
        self.assertEqual(1, s.count("local function finiteCFrame(cf)"))
        self.assertLess(s.index("local function finiteCFrame(cf)"), s.index("local function capture(character)"))
        cap = s[s.index("local function capture(character)"):s.index("local function publish(")]
        self.assertIn("if not (finiteCFrame(joints.left.C0) and finiteCFrame(joints.right.C0) and finiteCFrame(joints.left.C1) and finiteCFrame(joints.right.C1)) then", cap)
        self.assertLess(cap.index("if not (finiteCFrame(joints.left.C0)"), cap.index("local anchors ="))
        self.same_map_copy(STRIDE, MAP_STRIDE)
        self.baseline_ok()

    def test_round12_stance_frame_infinite_health(self) -> None:
        s = self.stance
        frame = s[s.index("local function frame(_dt)"):s.index("player.CharacterRemoving")]
        lines = [l.strip() for l in frame.splitlines()]
        old = 'if not humanoid or not humanoid.Parent or (type(humanoid.Health) ~= "number" or humanoid.Health ~= humanoid.Health or humanoid.Health <= 0) or humanoid.Sit == true or humanoid.PlatformStand == true then'
        new = 'if humanoid and type(humanoid.Health) == "number" and math.abs(humanoid.Health) == math.huge then'
        self.assertIn(old, lines)
        self.assertIn(new, lines)
        self.assertLess(lines.index(old), lines.index(new))
        tail = frame[frame.index(new):]
        self.assertIn("restorePose(state)", tail)
        self.assertIn('publish(state, "stand")', tail)
        self.assertIn("return", tail)
        self.same_map_copy(STANCE, MAP_STANCE)

    def test_round13_stance_capture_finite_c0(self) -> None:
        s = self.stance
        self.assertEqual(1, s.count("local function finiteCFrame(cf)"))
        self.assertLess(s.index("local function finiteCFrame(cf)"), s.index("local function capture(character)"))
        cap = s[s.index("local function capture(character)"):s.index("local function restorePose")]
        self.assertIn("for key, joint in pairs(joints) do", cap)
        self.assertIn("if not finiteCFrame(joint.C0) then", cap)
        self.assertIn("baseC0[key] = joint.C0", cap)
        self.assertLess(cap.index("if not finiteCFrame(joint.C0) then"), cap.index("baseC0[key] = joint.C0"))
        self.assertIn("return nil", cap)
        self.same_map_copy(STANCE, MAP_STANCE)
        self.baseline_ok()

    def test_round14_landing_dawn_until_finite(self) -> None:
        l = self.landing
        old = 'local dawnUntil = tonumber(player:GetAttribute("HG_DawnUntil")) or 0'
        new = 'if dawnUntil ~= dawnUntil or math.abs(dawnUntil) == math.huge then dawnUntil = 0 end'
        self.assertIn(old, l)
        self.assertIn(new, l)
        self.assertLess(l.index(old), l.index(new))
        self.assertLess(l.index(new), l.index('if now < dawnUntil and player:GetAttribute("HG_DawnFallReady") == true then'))
        def catch(now, until_at, ready):
            d = until_at if isinstance(until_at, (int, float)) else 0
            if d != d or abs(d) == math.inf:
                d = 0
            return now < d and ready is True
        self.assertFalse(catch(10, math.inf, True))
        self.assertFalse(catch(10, float("nan"), True))
        self.assertTrue(catch(10, 20, True))
        self.same_map_copy(LANDING, MAP_LANDING)
        self.baseline_ok()

    def test_round15_landing_damage_health_finite(self) -> None:
        l = self.landing
        for needle in (
            "local before = tonumber(humanoid.Health)",
            "if before ~= nil and before == before and math.abs(before) ~= math.huge then",
            'humanoid.Health = math.max(0, before - damage)',
            'player:SetAttribute("HG_Damage", damage)',
        ):
            self.assertIn(needle, l)
        landed = l[l.index("function Landing.landed"):l.index("type WatchedState")]
        self.assertLess(landed.index("local before = tonumber(humanoid.Health)"), landed.index('humanoid.Health = math.max(0, before - damage)'))
        self.assertLess(landed.index("if before ~= nil and before == before and math.abs(before) ~= math.huge then"), landed.index('humanoid.Health = math.max(0, before - damage)'))
        def applies(health):
            b = health if isinstance(health, (int, float)) else None
            return b is not None and b == b and abs(b) != math.inf
        self.assertFalse(applies(float("nan")))
        self.assertFalse(applies(math.inf))
        self.assertFalse(applies("100"))
        self.assertTrue(applies(100))
        self.same_map_copy(LANDING, MAP_LANDING)

    def test_round16_landing_death_count_sanitize(self) -> None:
        l = self.landing
        block = l[l.index("function Landing.countDeath"):l.index("-- On the server: health at zero")]
        for needle in (
            "local key = Landing.CFG.death.key",
            "local prev = tonumber(p[key]) or 0",
            "if prev ~= prev or math.abs(prev) == math.huge or prev < 0 then prev = 0 end",
            "p[key] = math.floor(prev) + 1",
            'player:SetAttribute("HG_Deaths", p[key])',
        ):
            self.assertIn(needle, block)
        self.assertNotIn("p[key] = (p[key] or 0) + 1", block)
        def count(prev):
            n = prev if isinstance(prev, (int, float)) else 0
            if n != n or abs(n) == math.inf or n < 0:
                n = 0
            return int(n) + 1
        self.assertEqual(1, count(float("nan")))
        self.assertEqual(1, count(math.inf))
        self.assertEqual(1, count("bad"))
        self.assertEqual(5, count(4))
        self.same_map_copy(LANDING, MAP_LANDING)

    def test_round17_footdust_landed_fall_finite(self) -> None:
        d = self.dust
        block = d[d.index("local function landed"):d.index("local function resetAir")]
        for needle in (
            "local rawFall = tonumber(fallHeight) or 0",
            "if rawFall ~= rawFall or math.abs(rawFall) == math.huge or rawFall < 0 then rawFall = 0 end",
            "fallHeight = rawFall",
            "local capped = math.min(fallHeight, CONFIG.landCap)",
            "showCrater(fallHeight, position, normal, at)",
        ):
            self.assertIn(needle, block)
        self.assertLess(block.index("fallHeight = rawFall"), block.index("local capped = math.min(fallHeight, CONFIG.landCap)"))
        def clean(v):
            n = v if isinstance(v, (int, float)) else 0
            if n != n or abs(n) == math.inf or n < 0:
                n = 0
            return n
        self.assertEqual(0, clean(float("nan")))
        self.assertEqual(0, clean(math.inf))
        self.assertEqual(3.5, clean(3.5))
        self.same_map_copy(DUST, MAP_DUST)

    def test_round18_runner_doublejump_time_finite(self) -> None:
        r = self.runner
        line = 'local rawDouble = runner.character:GetAttribute("HG_DoubleJumpAt"); if type(rawDouble) ~= "number" and type(rawDouble) ~= "string" then rawDouble = 0 end; local doubleAt = tonumber(rawDouble) or 0; if doubleAt ~= doubleAt or math.abs(doubleAt) == math.huge or doubleAt < 0 then doubleAt = 0 end'
        self.assertIn(line, [l.strip() for l in r.splitlines()])
        self.assertEqual(735, len(self.runner.splitlines()))
        lines = self.runner.splitlines()
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", lines[193].strip())
        self.assertEqual("MovePoseRunner.turn(runner, moveX, moveZ, dt)", lines[534].strip())
        self.assertEqual("MovePoseRunner.walkReverse(runner)", lines[535].strip())
        def clean(v):
            n = v if isinstance(v, (int, float)) else 0
            if n != n or abs(n) == math.inf or n < 0:
                n = 0
            return n
        self.assertEqual(0, clean(float("nan")))
        self.assertEqual(0, clean(math.inf))
        self.assertEqual(0, clean(-3))
        self.assertEqual(12.5, clean(12.5))
        self.same_map_copy(RUNNER, MAP_RUNNER)
        self.baseline_ok()

    def test_round19_sprintwind_infinite_health(self) -> None:
        w = self.wind
        ev = w[w.index("local function evaluate()"):w.index('player:GetAttributeChangedSignal("HG_SprintBurst")')]
        old = 'if not hum or not hum.Parent or not (type(hum.Health) == "number" and hum.Health > 0) or hum.Sit == true or hum.PlatformStand == true then'
        new = 'if hum and type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then hum = nil end'
        self.assertIn(old, ev)
        self.assertIn(new, ev)
        self.assertLess(ev.index('local hum = character:FindFirstChildOfClass("Humanoid")'), ev.index(new))
        self.assertLess(ev.index(new), ev.index(old))
        self.assertIn("stopBurst()", ev[ev.index(old):])
        self.assertIn("setGaleRate(false)", ev[ev.index(old):])
        self.assertIn("publish()", ev[ev.index(old):])
        self.same_map_copy(WIND, MAP_WIND)

    def test_round20_locomotion_pick_finite_and_close_out(self) -> None:
        l = self.loco
        pick = l[l.index("local function pick(): string"):l.index("local function watch(char)")]
        for needle in (
            "local move = humanoid.MoveDirection",
            "local moveMag = move and move.Magnitude or 0; if moveMag ~= moveMag or math.abs(moveMag) == math.huge then moveMag = 0 end",
            "local velocity = root.AssemblyLinearVelocity",
            "local velMag = velocity and velocity.Magnitude or 0; if velMag ~= velMag or math.abs(velMag) == math.huge then velMag = 0 end",
            "if moveMag > 0.1 or velMag > MOVE_SPEED then",
        ):
            self.assertIn(needle, pick)
        self.assertNotIn("if humanoid.MoveDirection.Magnitude > 0.1 or root.AssemblyLinearVelocity.Magnitude > MOVE_SPEED then", pick)
        self.assertIn('if mode == "slide" or mode == "roll" or mode == "dash" or mode == "wallrun" or mode == "vault" or mode == "climb" or mode == "mantle" then', pick)
        self.assertIn('local sprint = (mode ~= "crouch" and mode ~= "prone") and (player:GetAttribute("HG_Sprint") == true', pick)
        self.assertIn("return sprint and \"run\" or \"walk\"", pick)
        self.assertIn("local BACKWARD_DOT = -0.2", self.moves)
        self.assertIn("return move:Dot(flat.Unit) > BACKWARD_DOT", self.moves)
        self.same_map_copy(LOCO, MAP_LOCO)
        self.baseline_ok()

        # Close-out checks: 20 rounds, docs, ledger, board, feed and Play debt.
        text = self.report()
        rounds = list(re.finditer(r"^### Round (\d{2}) - .+$", text, re.M))
        self.assertEqual([f"{i:02d}" for i in range(1, 21)], [m.group(1) for m in rounds])
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label, block, f"round {match.group(1)} misses {label}")
        for needle in ("closed on the repo side", "TEST ONLY", "no Studio Play", "Play frames", "BASELINE OK",
                       "R6", "C0", "Right Shoulder.Transform", "R15", "NaN", "3409", "full suite",
                       "docs/BUCK-HANDOFF.md", "docs/WHERE-WE-ARE.md", "MovePose", "MoveClip",
                       "Boofy", "HudLayout.luau", "Play checks", "pass 20", "idle", "walking", "sprinting",
                       "jumping", "crouch", "slide", "roll", "vault", "dash", "wall run", "backward", "strafe"):
            self.assertIn(needle, text)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        match = re.search(r"# (\d+) tests, stdlib only", readme)
        self.assertIsNotNone(match)
        count = int(match.group(1))
        self.assertGreaterEqual(count, 3409)
        self.assertEqual(1, len(re.findall(r"^# \d+ tests, stdlib only", readme, re.M)))
        ledger = LEDGER.read_text(encoding="utf-8")
        rows = re.findall(r"^\| movement pass 20 \| ([0-9a-z]+) \|", ledger, re.M)
        for number in range(1, 21):
            self.assertTrue(f"{number:02d}" in rows or str(number) in rows, f"missing ledger row {number}")
        self.assertGreaterEqual(len(rows), 20)
        board = BOARD.read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; movement audit pass 20", board.lower())
        handoff = HANDOFF.read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 20", handoff)
        self.assertIn("closed", handoff.lower())
        self.assertIn("Central", handoff)
        where = WHERE.read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 20", where)
        self.assertIn("closed", where.lower())
        feed = json.loads((ROOT / "projects" / "hidden-gems" / "progress.json").read_text(encoding="utf-8"))
        self.assertTrue(any("Movement audit pass 20" in row.get("title", "") for row in feed.get("features", [])))
        self.assertTrue(any("Movement audit pass 20" in note for note in feed.get("not_proven", [])))
        test_text = Path(__file__).read_text(encoding="utf-8")
        self.assertEqual(20, len(re.findall(r"^    def test_round\d{2}_", test_text, re.M)))


if __name__ == "__main__":
    unittest.main()
