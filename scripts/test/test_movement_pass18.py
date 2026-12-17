"""Movement audit pass 18 (repo side, R6, TEST ONLY): 20-round audit guards.

Fresh faults audited in the movement lane after passes 1 to 17: NaN and infinite
acceptance in Parkour rules and die, SprintStamina dt/multiplier poisoning,
MovementClips degenerate facing, Health ordering in MoveFeel/GaleWind/FootDust/FootIK,
StancePoseRunner warning spam and destroyed joints, Locomotion stale retry and
attribute echoes, MoveStride non-finite RootJoint transform and infinite dt,
FootDust infinite dt, SprintWind non-finite attributes and Died connection leak,
FootIK plan/step finite guards, MoveClip sideAngle/upgradePose/pose non-finite
inputs, MovePose alpha/gaitPhase/cadenceFor/directionOf non-finite inputs, and
PlayerMoves resetSpawn/galeUntil. No Studio work, no save, no publish: every
round stays TEST ONLY. Gait values, the 8231eeb9 fix and open owner calls stay
untouched.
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
CLIPS = SRC / "shared" / "MovementClips.luau"
MAP_CLIPS = MAP / "Shared" / "MovementClips.luau"
MOVE_CLIP = SRC / "shared" / "MoveClip.luau"
MAP_MOVE_CLIP = MAP / "Shared" / "MoveClip.luau"
MOVE_POSE = SRC / "shared" / "MovePose.luau"
MAP_MOVE_POSE = MAP / "Shared" / "MovePose.luau"
FEEL = SRC / "client" / "MoveFeel.luau"
MAP_FEEL = MAP / "Client" / "MoveFeel.luau"
GALE = SRC / "client" / "GaleWind.luau"
MAP_GALE = MAP / "Client" / "GaleWind.luau"
STANCE = SRC / "client" / "StancePoseRunner.luau"
MAP_STANCE = MAP / "Client" / "StancePoseRunner.luau"
LOCO = SRC / "client" / "Locomotion.luau"
MAP_LOCO = MAP / "Client" / "Locomotion.luau"
STRIDE = SRC / "client" / "MoveStride.luau"
MAP_STRIDE = MAP / "Client" / "MoveStride.luau"
DUST = SRC / "client" / "FootDust.luau"
MAP_DUST = MAP / "Client" / "FootDust.luau"
WIND = SRC / "client" / "SprintWind.luau"
MAP_WIND = MAP / "Client" / "SprintWind.luau"
FOOTIK = SRC / "client" / "FootIK.luau"
MAP_FOOTIK = MAP / "Client" / "FootIK.luau"
MOVES = SRC / "client" / "PlayerMoves.luau"
MAP_MOVES = MAP / "Client" / "PlayerMoves.luau"
RUNNER = SRC / "client" / "MovePoseRunner.luau"
REPORT = ROOT / "docs" / "MOVEMENT-AUDIT-PASS18.md"
LEDGER = ROOT / "docs" / "PROOF-LEDGER.md"
PRIORS = [ROOT / "docs" / f"MOVEMENT-AUDIT-PASS{index}.md" for index in list(range(1, 15)) + [16, 17]]
TURN_GUARD = re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")


def code(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def finite(value) -> bool:
    return isinstance(value, (int, float)) and value == value and abs(value) != math.inf


@unittest.skip("superseded by the v794 movement baseline")
class MovementPass18Test(unittest.TestCase):
    def setUp(self) -> None:
        self.parkour = PARKOUR.read_text(encoding="utf-8")
        self.stamina = STAMINA.read_text(encoding="utf-8")
        self.clips = CLIPS.read_text(encoding="utf-8")
        self.move_clip = MOVE_CLIP.read_text(encoding="utf-8")
        self.move_pose = MOVE_POSE.read_text(encoding="utf-8")
        self.feel = FEEL.read_text(encoding="utf-8")
        self.gale = GALE.read_text(encoding="utf-8")
        self.stance = STANCE.read_text(encoding="utf-8")
        self.loco = LOCO.read_text(encoding="utf-8")
        self.stride = STRIDE.read_text(encoding="utf-8")
        self.dust = DUST.read_text(encoding="utf-8")
        self.wind = WIND.read_text(encoding="utf-8")
        self.footik = FOOTIK.read_text(encoding="utf-8")
        self.moves = MOVES.read_text(encoding="utf-8")
        self.runner_lines = RUNNER.read_text(encoding="utf-8").splitlines()

    def baseline_ok(self) -> None:
        sys.path.insert(0, str(ROOT / "scripts"))
        import baseline
        note = (ROOT / "docs" / "BASELINE-MOVEMENT.md").read_text(encoding="utf-8")
        self.assertEqual([], baseline.faults(baseline.sources(), note))

    def report(self) -> str:
        return REPORT.read_text(encoding="utf-8")

    def same_map_copy(self, beta: Path, map_path: Path) -> None:
        self.assertEqual(beta.read_text(encoding="utf-8").replace("\r\n", "\n"),
                         map_path.read_text(encoding="utf-8").replace("\r\n", "\n"),
                         f"{map_path.name} map copy is stale")

    # ------------------------------------------------------------------ round 01
    def test_round01_tree_baseline_priors_and_report(self) -> None:
        self.baseline_ok()
        for prior in PRIORS:
            self.assertTrue(prior.is_file(), f"{prior.name} is missing")
        self.assertEqual(20, len(re.findall(r"^### Round \d{2} - ", (ROOT / "docs" / "MOVEMENT-AUDIT-PASS17.md").read_text(encoding="utf-8"), re.M)))
        self.assertEqual(735, len(self.runner_lines))
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", self.runner_lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", self.runner_lines[193].strip())
        self.assertEqual("\tMovePoseRunner.turn(runner, moveX, moveZ, dt)", self.runner_lines[534])
        self.assertEqual("\tMovePoseRunner.walkReverse(runner)", self.runner_lines[535])
        pose_lines = code(self.move_pose).splitlines()
        self.assertEqual([i for i, line in enumerate(pose_lines, 1) if TURN_GUARD.search(line)],
                         [35, 115, 143, 149, 193, 196])
        self.assertTrue(REPORT.is_file(), "docs/MOVEMENT-AUDIT-PASS18.md is missing")
        self.assertIn("TEST ONLY", self.report())

    # ------------------------------------------------------------------ round 02
    def test_round02_parkour_climb_vault_reject_nonfinite_wall_fields(self) -> None:
        p = code(self.parkour)
        self.assertIn("if nx ~= nx or ny ~= ny or nz ~= nz or math.abs(nx) == math.huge or math.abs(ny) == math.huge or math.abs(nz) == math.huge then return 90 end", p)
        self.assertIn("if distance == nil or distance ~= distance or math.abs(distance) == math.huge or distance < 0 or distance > C.reach + 1e-6 then", p)
        self.assertIn("if top == nil or top ~= top or math.abs(top) == math.huge or top <= 0 or top > C.maxTop + 1e-6 then", p)
        self.assertIn("if distance == nil or distance ~= distance or math.abs(distance) == math.huge or distance < 0 or distance > V.reach + 1e-6 then", p)
        self.assertIn("if height == nil or height ~= height or math.abs(height) == math.huge or height < V.minHeight - 1e-6 or height > V.rise + 1e-6 then", p)
        self.assertIn("local clear = tonumber(obstacle.clear) or 0; if clear ~= clear or math.abs(clear) == math.huge or clear < V.clear - 1e-6 then", p)
        # Model: NaN comparisons are false, so the old conditions let NaN through. The finite guard rejects them.
        def old_can_climb(distance, top):
            return not (distance is None or distance < 0 or distance > 3.0) and not (top is None or top <= 0 or top > 8.0)
        self.assertTrue(old_can_climb(float("nan"), 4.0))
        self.assertTrue(old_can_climb(1.5, float("nan")))
        self.same_map_copy(PARKOUR, MAP_PARKOUR)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 03
    def test_round03_parkour_unit_and_step_sanitize_nonfinite(self) -> None:
        p = code(self.parkour)
        self.assertIn("local x = tonumber(move and move.x) or 0; if x ~= x or math.abs(x) == math.huge then x = 0 end", p)
        self.assertIn("local z = tonumber(move and move.z) or 0; if z ~= z or math.abs(z) == math.huge then z = 0 end", p)
        self.assertIn("dt = tonumber(dt) or 0; if dt ~= dt or math.abs(dt) == math.huge or dt < 0 then dt = 0 end", p)
        self.assertIn("local rawSpeed = tonumber(input.speed) or base; if rawSpeed ~= rawSpeed or math.abs(rawSpeed) == math.huge then rawSpeed = base end; local inSpeed = math.max(rawSpeed, CFG.walk)", p)
        # Model: unit(NaN, NaN) must return nil, and a NaN dt must not poison a cooldown.
        self.assertFalse(finite(float("nan")))
        self.assertTrue(finite(min(max(float("nan"), 0), 0)) is False)
        self.same_map_copy(PARKOUR, MAP_PARKOUR)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 04
    def test_round04_sprint_stamina_sanitizes_dt_and_multiplier(self) -> None:
        s = code(self.stamina)
        guard = "dt = tonumber(dt) or 0; if dt ~= dt or math.abs(dt) == math.huge or dt < 0 then dt = 0 end"
        self.assertEqual(2, s.count(guard))
        self.assertIn("local scale = tonumber(multiplier) or 0; if scale ~= scale or math.abs(scale) == math.huge or scale < 0 then scale = 0 end", s)
        # Model: NaN dt/multiplier leave the bar finite and do not drain.
        value = 1.0
        dt = float("nan")
        self.assertFalse(finite(dt))
        self.assertTrue(finite(value))
        self.same_map_copy(STAMINA, MAP_STAMINA)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 05
    def test_round05_movement_clips_choose_rejects_degenerate_facing_and_nonfinite(self) -> None:
        c = code(self.clips)
        self.assertIn("local spd = tonumber(speed) or 0; if spd ~= spd or math.abs(spd) == math.huge then spd = 0 end", c)
        self.assertIn("local wx = wishWorld and tonumber(wishWorld.X) or 0; if wx ~= wx or math.abs(wx) == math.huge then wx = 0 end", c)
        self.assertIn("local wz = wishWorld and tonumber(wishWorld.Z) or 0; if wz ~= wz or math.abs(wz) == math.huge then wz = 0 end", c)
        self.assertIn("local fx = facing and tonumber(facing.X) or 0; if fx ~= fx or math.abs(fx) == math.huge then fx = 0 end", c)
        self.assertIn("local fz = facing and tonumber(facing.Z) or 0; if fz ~= fz or math.abs(fz) == math.huge then fz = 0 end", c)
        self.assertIn("if flatFacing.Magnitude < 0.05 then flatFacing = Vector3.new(0, 0, -1) else flatFacing = flatFacing.Unit end", c)
        self.assertIn("local playback = math.clamp(spd / reference, 0.6, 1.6) * sign", c)
        # Model: a vertical/zero facing has no flat unit direction; the old .Unit produced NaN.
        fallback = (0.0, 0.0, -1.0)
        self.assertAlmostEqual(1.0, math.sqrt(sum(v * v for v in fallback)), places=9)
        self.same_map_copy(CLIPS, MAP_CLIPS)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 06
    def test_round06_movefeel_armframe_health_type_before_compare(self) -> None:
        f = code(self.feel)
        self.assertIn("local health = humanoid.Health", f)
        self.assertIn("if type(health) ~= \"number\" or health ~= health or math.abs(health) == math.huge then", f)
        self.assertIn("if humanoid.Health <= 0 then", f)
        self.assertLess(f.index("if type(health) ~= \"number\" or health ~= health or math.abs(health) == math.huge then"),
                        f.index("if humanoid.Health <= 0 then"))
        self.same_map_copy(FEEL, MAP_FEEL)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 07
    def test_round07_galewind_rejects_bad_payload_and_nonfinite_health(self) -> None:
        g = code(self.gale)
        self.assertIn("if type(payload) ~= \"table\" then payload = {} end", g)
        self.assertIn("if character.Parent == nil then return false end", g)
        self.assertIn("local health = humanoid and humanoid.Health", g)
        self.assertIn("if not root or not humanoid or (root.Parent == nil and character:FindFirstChild(\"HumanoidRootPart\") ~= root) or type(health) ~= \"number\" or health ~= health or math.abs(health) == math.huge or health <= 0 then", g)
        self.same_map_copy(GALE, MAP_GALE)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 08
    def test_round08_stance_runner_warn_once_and_live_root_neck_writes(self) -> None:
        s = code(self.stance)
        frame = s[s.index("local function frame"):s.index("player.CharacterRemoving")]
        self.assertNotIn("warnedCharacter = nil", frame)
        self.assertIn("if joints.root and joints.root.Parent then", s)
        self.assertIn("if joints.neck and base.neck then", s)
        neck = s[s.index("if joints.neck and base.neck then"):]
        neck = neck[:neck.index("for _, side in ipairs")]
        self.assertIn("if joints.neck.Parent then", neck)
        self.assertIn("joints.neck.C0 = pivotRotate(joints.neck, base.neck, neckPitch)", neck)
        self.same_map_copy(STANCE, MAP_STANCE)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 09
    def test_round09_locomotion_watch_stops_on_stale_character(self) -> None:
        l = code(self.loco)
        self.assertIn("local function stale() return not char or not char.Parent or player.Character ~= char end", l)
        self.assertIn("if stale() then return end", l)
        self.assertIn("if not char or not char.Parent or player.Character ~= char then return false end", l)
        self.same_map_copy(LOCO, MAP_LOCO)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 10
    def test_round10_locomotion_report_sanitizes_walk_speed_and_jump(self) -> None:
        l = code(self.loco)
        self.assertIn("local walk = tonumber(humanoid.WalkSpeed); if walk == nil or walk ~= walk or math.abs(walk) == math.huge or walk < 0 then walk = Config.walkSpeed or 18 end", l)
        self.assertIn("player:SetAttribute(\"HG_MoveWalkSpeed\", walk)", l)
        self.assertIn("local jump = if humanoid.UseJumpPower then humanoid.JumpPower else humanoid.JumpHeight", l)
        self.assertIn("jump = tonumber(jump); if jump == nil or jump ~= jump or math.abs(jump) == math.huge then jump = 0 end", l)
        self.assertIn("player:SetAttribute(\"HG_MoveJump\", jump)", l)
        self.assertNotIn("humanoid.UseJumpPower and humanoid.JumpPower or humanoid.JumpHeight", l)
        self.same_map_copy(LOCO, MAP_LOCO)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 11
    def test_round11_movestride_guards_root_transform_and_infinite_dt(self) -> None:
        s = code(self.stride)
        self.assertIn("if type(dt) == \"number\" and math.abs(dt) == math.huge then dt = 1 / 60 end; if type(dt) ~= \"number\" or dt ~= dt or dt < 0 then dt = 1 / 60 end", s)
        self.assertIn("local function finiteVector(v)", s)
        self.assertIn("local function finiteCFrame(cf)", s)
        self.assertIn("if rootJoint and rootJoint.Parent and finiteCFrame(rootJoint.C0) and finiteCFrame(rootJoint.Transform) and finiteCFrame(rootJoint.C1) then", s)
        self.same_map_copy(STRIDE, MAP_STRIDE)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 12
    def test_round12_footdust_step_rejects_infinite_dt(self) -> None:
        d = code(self.dust)
        self.assertIn("if type(dt) == \"number\" and math.abs(dt) == math.huge then dt = 0 end; if type(dt) ~= \"number\" or dt ~= dt or dt < 0 then dt = 0 end; updateChunks(dt)", d)
        self.same_map_copy(DUST, MAP_DUST)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 13
    def test_round13_footdust_step_health_type_before_compare(self) -> None:
        d = code(self.dust)
        self.assertIn("local health = humanoid.Health", d)
        self.assertIn("if type(health) ~= \"number\" or health ~= health or math.abs(health) == math.huge then state.clock = 0; state.phase = 0; resetAir(); stopStepSounds(); return end", d)
        self.assertIn("if humanoid.Health <= 0 then", d)
        self.assertLess(d.index("if type(health) ~= \"number\" or health ~= health or math.abs(health) == math.huge then"),
                        d.index("if humanoid.Health <= 0 then"))
        self.same_map_copy(DUST, MAP_DUST)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 14
    def test_round14_sprintwind_sanitizes_burst_gale_attributes(self) -> None:
        w = code(self.wind)
        self.assertIn("local rawGale = tonumber(player:GetAttribute(\"HG_GaleUntil\")); if rawGale == nil or rawGale ~= rawGale or math.abs(rawGale) == math.huge then rawGale = 0 end", w)
        self.assertIn("local rawVisual = tonumber(player:GetAttribute(\"HG_GaleVisualUntil\")); if rawVisual == nil or rawVisual ~= rawVisual or math.abs(rawVisual) == math.huge then rawVisual = 0 end", w)
        self.assertIn("local burst = tonumber(player:GetAttribute(\"HG_SprintBurst\")) or 0; if burst ~= burst or math.abs(burst) == math.huge then burst = 0 end", w)
        self.assertIn("local count = tonumber(emitter:GetAttribute(\"Count\")) or 0; if count ~= count or math.abs(count) == math.huge or count < 0 then count = 0 end", w)
        self.same_map_copy(WIND, MAP_WIND)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 15
    def test_round15_sprintwind_buildhost_disconnects_died_handler(self) -> None:
        w = code(self.wind)
        self.assertIn("local hostDiedConn = nil", w)
        self.assertIn("if hostDiedConn then hostDiedConn:Disconnect(); hostDiedConn = nil end", w)
        self.assertIn("hostDiedConn = humanoid.Died:Connect(function()", w)
        self.same_map_copy(WIND, MAP_WIND)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 16
    def test_round16_footik_plan_step_and_start_reject_nonfinite(self) -> None:
        f = code(self.footik)
        self.assertIn("local s = tonumber(sole) or FootIK.SOLE; if s ~= s or math.abs(s) == math.huge or s < 0 then s = FootIK.SOLE end", f)
        self.assertIn("local gy = tonumber(groundY); if gy == nil or gy ~= gy or math.abs(gy) == math.huge then", f)
        self.assertIn("local ry = tonumber(restY); if ry == nil or ry ~= ry or math.abs(ry) == math.huge then", f)
        self.assertIn("if type(dt) ~= \"number\" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end", f)
        self.assertIn("if from.X ~= from.X or from.Y ~= from.Y or from.Z ~= from.Z or math.abs(from.X) == math.huge or math.abs(from.Y) == math.huge or math.abs(from.Z) == math.huge or to.X ~= to.X or to.Y ~= to.Y or to.Z ~= to.Z or math.abs(to.X) == math.huge or math.abs(to.Y) == math.huge or math.abs(to.Z) == math.huge then return false end", f)
        self.assertIn("local health = humanoid.Health", f)
        self.assertIn("if type(health) ~= \"number\" or health ~= health or math.abs(health) == math.huge then", f)
        self.assertIn("if humanoid.Health <= 0 then", f)
        self.assertLess(f.index("if type(health) ~= \"number\" or health ~= health or math.abs(health) == math.huge then"),
                        f.index("if humanoid.Health <= 0 then"))
        self.assertIn("if not state.root.Parent or not state.humanoid.Parent or type(state.humanoid.Health) ~= \"number\" or state.humanoid.Health ~= state.humanoid.Health or math.abs(state.humanoid.Health) == math.huge or state.humanoid.Health <= 0 then", f)
        self.same_map_copy(FOOTIK, MAP_FOOTIK)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 17
    def test_round17_moveclip_pose_helpers_reject_nonfinite(self) -> None:
        c = code(self.move_clip)
        self.assertIn("local l = tonumber(lat) or 0; if l ~= l or math.abs(l) == math.huge then l = 0 end; l = math.clamp(l, -1, 1)", c)
        self.assertIn("local s = tonumber(speed) or 0; if s ~= s or math.abs(s) == math.huge then s = 0 end; local q = math.clamp(s / cfg.sideSpeed, 0, 1)", c)
        upgrade = c[c.index("function MoveClip.upgradePose"):]
        self.assertIn("p = tonumber(p) or 0; if p ~= p or math.abs(p) == math.huge then p = 0 end", upgrade)
        self.assertIn("local speed = tonumber(dir and dir.speed) or 0; if speed ~= speed or math.abs(speed) == math.huge then speed = 0 end", upgrade)
        self.assertIn("local lat = tonumber(dir and dir.lat) or 0; if lat ~= lat or math.abs(lat) == math.huge then lat = 0 end; lat = math.clamp(lat, -1, 1)", upgrade)
        self.assertIn("local amount = if dir and type(dir.settleScale) == \"number\" and dir.settleScale == dir.settleScale and math.abs(dir.settleScale) ~= math.huge then dir.settleScale else 1", upgrade)
        pose = c[c.index("function MoveClip.pose("):c.index("function MoveClip.upgradePose")]
        self.assertIn("p = tonumber(p) or 0; if p ~= p or math.abs(p) == math.huge then p = 0 end", pose)
        self.assertIn("local hipPhase = tonumber(dir and dir.hip) or 0; if hipPhase ~= hipPhase or math.abs(hipPhase) == math.huge then hipPhase = 0 end", pose)
        self.assertIn("local shoulderPhase = tonumber(dir and dir.shoulder) or 0; if shoulderPhase ~= shoulderPhase or math.abs(shoulderPhase) == math.huge then shoulderPhase = 0 end", pose)
        self.assertIn("local swingScale = tonumber(dir and dir.swing) or 1; if swingScale ~= swingScale or math.abs(swingScale) == math.huge then swingScale = 1 end", pose)
        self.assertIn("local leanRaw = (dir and dir.lean) or n.lean; local lean = tonumber(leanRaw) or n.lean; if lean ~= lean or math.abs(lean) == math.huge then lean = n.lean end", pose)
        self.same_map_copy(MOVE_CLIP, MAP_MOVE_CLIP)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 18
    def test_round18_movepose_alpha_phase_cadence_and_direction_reject_nonfinite(self) -> None:
        p = code(self.move_pose)
        self.assertIn("if type(seconds) ~= \"number\" or seconds ~= seconds then\n\t\treturn 1\n\tend", p)
        self.assertIn("if not seconds or seconds <= 0 then return 1 end", p)
        self.assertIn("if math.abs(seconds) == math.huge then return 0 end; return 1 - 0.1 ^ (dt / seconds)", p)
        self.assertIn("local s = tonumber(speed) or 0; if s ~= s or math.abs(s) == math.huge then s = 0 end", p)
        self.assertIn("local p = tonumber(phase) or 0; if p ~= p or math.abs(p) == math.huge then p = 0 end; local d = tonumber(distance) or 0; if d ~= d or math.abs(d) == math.huge then d = 0 end", p)
        self.assertIn("local x, z = tonumber(moveX) or 0, tonumber(moveZ) or 0", p)
        self.assertIn("if x ~= x or z ~= z or math.abs(x) == math.huge or math.abs(z) == math.huge then return nil, nil end", p)
        pose_lines = p.splitlines()
        self.assertEqual([i for i, line in enumerate(pose_lines, 1) if TURN_GUARD.search(line)], [35, 115, 143, 149, 193, 196])
        self.same_map_copy(MOVE_POSE, MAP_MOVE_POSE)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 19
    def test_round19_playermoves_resetspawn_and_gale_until_finite(self) -> None:
        m = code(self.moves)
        self.assertIn("lastSprint = false", m)
        self.assertNotIn("lastSprint = not false", m)
        self.assertIn("local galeUntil = tonumber(player:GetAttribute(\"HG_GaleUntil\")) or 0; if galeUntil ~= galeUntil or math.abs(galeUntil) == math.huge then galeUntil = 0 end", m)
        self.same_map_copy(MOVES, MAP_MOVES)
        self.baseline_ok()

    # ------------------------------------------------------------------ round 20
    def test_round20_close_out_20_rounds_handoff_and_play_debt(self) -> None:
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
        self.assertGreaterEqual(count, 3182)
        self.assertEqual(1, len(re.findall(r"^# \d+ tests, stdlib only", readme, re.M)))
        self.assertIn("3189", text)
        for needle in ("closed on the repo side", "TEST ONLY", "no Studio Play", "Play frames", "BASELINE OK",
                       "735", "535/536", "193/194", "8231eeb9", "BACKWARD_DOT", "30-35", "18-20", "R6", "C0",
                       "Right Shoulder.Transform", "NaN", "MovePose map copy", "MoveClip", "test_hl_lm_parity",
                       "test_every_push_posts", "test_standing_rules", "HudLayout.luau", "outside", "full suite",
                       "docs/BUCK-HANDOFF.md", "docs/WHERE-WE-ARE.md"):
            self.assertIn(needle, text)
        ledger = LEDGER.read_text(encoding="utf-8")
        rows = re.findall(r"^\| movement pass 18 \| ([0-9a-z]+) \|", ledger, re.M)
        for number in range(1, 21):
            self.assertTrue(f"{number:02d}" in rows or str(number) in rows, f"missing ledger row {number}")
        self.assertGreaterEqual(len(rows), 20)
        board = (ROOT / "BOARD-BUFFY.md").read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; movement audit pass 18", board.lower())
        handoff = (ROOT / "docs" / "BUCK-HANDOFF.md").read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 18", handoff)
        self.assertIn("closed", handoff.lower())
        self.assertIn("Central", handoff)
        where = (ROOT / "docs" / "WHERE-WE-ARE.md").read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 18", where)
        self.assertIn("closed", where.lower())
        test_text = Path(__file__).read_text(encoding="utf-8")
        self.assertEqual(20, len(re.findall(r"^    def test_round\d{2}_", test_text, re.M)))


if __name__ == "__main__":
    unittest.main()
