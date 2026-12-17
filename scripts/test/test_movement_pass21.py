"""Movement audit pass 21: fresh movement state fixes (TEST ONLY).

Pass 21 starts on main at caf42975 after pass 20 closure. Every round failed first on old source,
then passed after the fix. R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
No Studio Play was done: every round is TEST ONLY with exact Play checks in
docs/MOVEMENT-AUDIT-PASS21.md.
"""

from __future__ import annotations

import json
import math
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


@unittest.skip("superseded by the v794 movement baseline")
class MovementPass21Test(unittest.TestCase):
    def section(self, text: str, start: str, end: str) -> str:
        at = text.index(start)
        return text[at:text.index(end, at)]

    def same_map_copy(self, rel: str) -> None:
        folder = "Shared" if rel.startswith("shared/") else "Client"
        beta = SRC / rel
        target = MAP / folder / Path(rel).name
        self.assertEqual(beta.read_bytes(), target.read_bytes(), f"map copy differs: {rel}")

    def baseline_ok(self) -> None:
        result = subprocess.run(
            ["python3", "scripts/baseline.py", "verify"],
            cwd=ROOT,
            capture_output=True,
            text=True,
        )
        self.assertEqual(0, result.returncode, result.stdout + result.stderr)
        self.assertIn("BASELINE OK", result.stdout)

    def test_round01_parkour_slide_switch_off_keeps_speed(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        block = self.section(p, 'elseif state.mode == "slide" then', 'elseif state.mode == "roll" then')
        self.assertIn("if S.on then", block)
        self.assertLess(block.index("if S.on then"), block.index("state.speed = math.max(state.speed - S.decay * dt, S.floor)"))
        self.assertLess(block.index("state.speed = math.max(state.speed - S.decay * dt, S.floor)"), block.index("if not S.on or not grounded then"))
        def slide_step(speed, on, dt=0.1):
            if on:
                speed = max(speed - 8.0 * dt, 12.0)
            return speed
        self.assertEqual(24.0, slide_step(24.0, False))
        self.assertAlmostEqual(23.2, slide_step(24.0, True))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    def test_round02_parkour_roll_switch_off_no_speed_floor(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        block = self.section(p, 'elseif state.mode == "roll" then', 'elseif state.mode == "vault" then')
        self.assertIn("if not R.on or state.t <= 0 then", block)
        self.assertLess(block.index("if not R.on or state.t <= 0 then"), block.index("state.speed = math.max(state.speed, R.speed)"))
        self.assertNotIn('state.speed = math.max(state.speed, R.speed)\n\t\tif not R.on', block)
        def roll_step(speed, on, t, floor=22.0):
            if not on or t <= 0:
                return speed
            return max(speed, floor)
        self.assertEqual(20.0, roll_step(20.0, False, 0.2))
        self.assertEqual(20.0, roll_step(20.0, True, 0.0))
        self.assertEqual(22.0, roll_step(20.0, True, 0.2))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    def test_round03_parkour_dash_switch_off_no_speed_floor(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        block = self.section(p, 'elseif state.mode == "dash" then', 'elseif state.mode == "wallrun" then')
        self.assertIn("if not D.on or state.t <= 0 then", block)
        self.assertLess(block.index("if not D.on or state.t <= 0 then"), block.index("state.speed = math.max(state.speed, D.speed)"))
        self.assertNotIn('state.speed = math.max(state.speed, D.speed)\n\t\tif not D.on', block)
        def dash_step(speed, on, t, floor=60.0):
            if not on or t <= 0:
                return speed
            return max(speed, floor)
        self.assertEqual(26.0, dash_step(26.0, False, 0.1))
        self.assertEqual(26.0, dash_step(26.0, True, 0.0))
        self.assertEqual(60.0, dash_step(26.0, True, 0.1))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    def test_round04_parkour_vault_switch_off_no_speed_floor(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        block = self.section(p, 'elseif state.mode == "vault" then', 'elseif state.mode == "dash" then')
        self.assertIn("if not V.on or state.t <= 1e-6 then", block)
        self.assertLess(block.index("if not V.on or state.t <= 1e-6 then"), block.index("state.speed = math.max(state.speed, V.speed)"))
        self.assertLess(block.index("state.speed = math.max(state.speed, V.speed)"), block.index("if state.vaultDir then"))
        self.assertIn("state.vaultDir = nil", block)
        def vault_step(speed, on, t, floor=30.0):
            if not on or t <= 1e-6:
                return speed
            return max(speed, floor)
        self.assertEqual(20.0, vault_step(20.0, False, 0.2))
        self.assertEqual(20.0, vault_step(20.0, True, 0.0))
        self.assertEqual(30.0, vault_step(20.0, True, 0.2))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    def test_round05_parkour_move_starts_clear_boost(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        block = self.section(p, "local fallSpeed = tonumber(input.fallSpeed)", "local planSpeed = state.speed")
        chunks = block.split("elseif ")
        for label, minimum in (('state.mode = "dash"', 1), ('state.mode = "slide"', 1), ('state.mode = "roll"', 2), ('state.mode = "wallrun"', 1)):
            picked = [chunk for chunk in chunks if label in chunk]
            self.assertGreaterEqual(len(picked), minimum, label)
            for chunk in picked:
                self.assertIn("state.boosting = false", chunk, label)
        def started(boosting, mode):
            if mode in ("dash", "slide", "roll", "wallrun"):
                return False
            return boosting
        for mode in ("dash", "slide", "roll", "wallrun"):
            self.assertFalse(started(True, mode))
        self.assertTrue(started(True, "ground"))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    def test_round06_parkour_unit_huge_finite_direction(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        block = self.section(p, "local function unit(move)", "local function clampSpeed")
        self.assertIn("local scale = math.max(math.abs(x), math.abs(z))", block)
        self.assertIn("local nx, nz = x / scale, z / scale", block)
        self.assertIn("return { x = nx / m, z = nz / m }", block)
        def unit(x, z):
            scale = max(abs(x), abs(z))
            if scale < 0.01:
                return None
            nx, nz = x / scale, z / scale
            m = math.hypot(nx, nz)
            return nx / m, nz / m
        self.assertEqual((1.0, 0.0), unit(1e200, 0.0))
        self.assertAlmostEqual(0.6, unit(3.0, 4.0)[0])
        self.assertAlmostEqual(0.8, unit(3.0, 4.0)[1])
        self.assertIsNone(unit(0.0, 0.0))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    def test_round07_movepose_infinite_dt_alpha_and_step(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        alpha = self.section(p, "function MovePose.alpha(dt: number, seconds: number): number", "function MovePose.ease(")
        self.assertIn("if not dt or dt ~= dt or dt <= 0 or math.abs(dt) == math.huge then", alpha)
        step = self.section(p, "function MovePose.step(state, input, dt: number)", "local speed = tonumber(input.speed)")
        self.assertIn('input = input or {}; if type(dt) ~= "number" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end', step)
        def alpha(dt, seconds):
            if not isinstance(dt, (int, float)) or dt != dt or dt <= 0 or abs(dt) == math.inf:
                return 0
            if not isinstance(seconds, (int, float)) or seconds != seconds:
                return 1
            if seconds <= 0:
                return 1
            if abs(seconds) == math.inf:
                return 0
            return 1 - 0.1 ** (dt / seconds)
        def safe_dt(dt):
            if not isinstance(dt, (int, float)) or dt != dt or dt < 0 or abs(dt) == math.inf:
                return 0
            return dt
        self.assertEqual(0, alpha(math.inf, 0.18))
        self.assertEqual(0, safe_dt(math.inf))
        self.assertAlmostEqual(1 - 0.1 ** (0.09 / 0.18), alpha(0.09, 0.18))
        lines = p.splitlines()
        self.assertIn("turn = 0.18", lines[34])
        self.assertIn("function MovePose.turnToward", lines[114])
        self.assertIn("function MovePose.directionOf", lines[142])
        self.assertIn("local yaw = math.deg(math.atan2(-x, -z))", lines[148])
        self.assertIn("local name, yaw = MovePose.directionOf(input.moveX, input.moveZ)", lines[192])
        self.assertIn("state.yaw = MovePose.turnToward(state.yaw, yaw, dt, MovePose.EASE.turn)", lines[195])
        self.same_map_copy("shared/MovePose.luau")
        self.baseline_ok()

    def test_round08_movepose_travel_axis_huge_finite(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        travel = self.section(p, "function MovePose.travelAxis(along: number, lateral: number): (number, number)", "function MovePose.axisStep(")
        self.assertIn("local scale = math.max(math.abs(f), math.abs(r))", travel)
        self.assertIn("local mag = scale * math.sqrt((f / scale) ^ 2 + (r / scale) ^ 2)", travel)
        axis = self.section(p, "function MovePose.axisStep(right: number, forward: number, targetRight: number, targetForward: number, dt: number): (number, number)", "function MovePose.lockDistance")
        self.assertIn("local scale = math.max(math.abs(r), math.abs(f))", axis)
        self.assertIn("local mag = scale * math.sqrt((r / scale) ^ 2 + (f / scale) ^ 2)", axis)
        def travel(along, lateral):
            f, r = along, lateral
            if f < 0:
                f, r = -f, -r
            scale = max(abs(f), abs(r))
            if scale <= 1e-6:
                return 0, 1
            mag = scale * math.sqrt((f / scale) ** 2 + (r / scale) ** 2)
            return r / mag, f / mag
        def axis_step(r0, f0, tr, tf, dt):
            a = 1 - 0.1 ** (dt / 0.30)
            r = r0 + (tr - r0) * a
            f = f0 + (tf - f0) * a
            scale = max(abs(r), abs(f))
            if scale <= 1e-6:
                return 0, 1
            mag = scale * math.sqrt((r / scale) ** 2 + (f / scale) ** 2)
            return r / mag, f / mag
        self.assertEqual((0.0, 1.0), travel(1e200, 0.0))
        self.assertEqual((0.0, 1.0), travel(-1e200, 0.0))
        self.assertAlmostEqual(0.6, travel(4.0, 3.0)[0])
        self.assertEqual((1.0, 0.0), axis_step(0.0, 0.0, 1e200, 0.0, 10.0))
        self.same_map_copy("shared/MovePose.luau")
        self.baseline_ok()

    def test_round09_playermoves_wallrun_velocity_finite(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        at = m.rindex("if wallrunning and root then")
        block = m[at:m.index("if not climbing and root and (plan.jump", at)]
        guard = "if v.X ~= v.X or v.Y ~= v.Y or v.Z ~= v.Z or math.abs(v.X) == math.huge or math.abs(v.Y) == math.huge or math.abs(v.Z) == math.huge then v = Vector3.zero end"
        self.assertIn(guard, block)
        self.assertIn("root.AssemblyLinearVelocity = Vector3.new(v.X, 0, v.Z)", block)
        self.assertLess(block.index(guard), block.index("root.AssemblyLinearVelocity = Vector3.new(v.X, 0, v.Z)"))
        def wall_vel(vx, vy, vz):
            if any(x != x or abs(x) == math.inf for x in (vx, vy, vz)):
                return (0.0, 0.0, 0.0)
            return (vx, 0.0, vz)
        self.assertEqual((0.0, 0.0, 0.0), wall_vel(float("nan"), 0.0, 20.0))
        self.assertEqual((0.0, 0.0, 0.0), wall_vel(math.inf, 0.0, 20.0))
        self.assertEqual((4.0, 0.0, 20.0), wall_vel(4.0, -9.0, 20.0))
        self.same_map_copy("client/PlayerMoves.luau")
        self.baseline_ok()

    def test_round10_playermoves_jumprequest_consumes_press_before_gate_returns(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        at = m.index("UserInputService.JumpRequest:Connect(function()")
        req = m[at:m.index("player.CharacterAdded:Connect(function(character)\n\tbindJump(character)", at)]
        token_check = "if jumpPressToken == usedJumpPress then\n\t\treturn\n\tend"
        self.assertIn(token_check, req)
        after = req[req.index(token_check) + len(token_check):req.index("local now = os.clock()")]
        self.assertIn("usedJumpPress = jumpPressToken", after)
        self.assertLess(req.index(token_check), req.index("usedJumpPress = jumpPressToken", req.index(token_check)))
        def request(used, token, jumps, now, last, max_jumps=2, delay=0.2):
            if token == used:
                return used, "repeat-blocked"
            used = token
            if jumps >= max_jumps:
                return used, "max-blocked"
            if now - last <= delay:
                return used, "delay-blocked"
            return used, "jump"
        used, result = request(1, 2, 2, 10.0, 0.0)
        self.assertEqual((2, "max-blocked"), (used, result))
        used, result = request(used, 2, 1, 10.0, 9.95)
        self.assertEqual((2, "repeat-blocked"), (used, result))
        used, result = request(1, 2, 1, 10.0, 9.95)
        self.assertEqual((2, "delay-blocked"), (used, result))
        used, result = request(used, 3, 1, 10.3, 9.95)
        self.assertEqual((3, "jump"), (used, result))
        self.same_map_copy("client/PlayerMoves.luau")
        self.baseline_ok()

    def test_round11_playermoves_characteradded_clears_stale_stance_fields(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        start = m.rindex("player.CharacterAdded:Connect(function(character)")
        block = m[start:m.index("player.CharacterRemoving:Connect", start)]
        needles = (
            'player:SetAttribute("HG_StanceHeight", 0)',
            'player:SetAttribute("HG_StanceSpeed", 0)',
            'player:SetAttribute("HG_StanceStamina", 0)',
            'player:SetAttribute("HG_ClimbPhase", "none")',
            'player:SetAttribute("HG_ClimbTop", 0)',
            'player:SetAttribute("HG_ParkourMode", "ground")',
            'character:SetAttribute("HG_StanceHeight", 0)',
            'character:SetAttribute("HG_ClimbPhase", "none")',
            'character:SetAttribute("HG_ClimbTop", 0)',
        )
        for needle in needles:
            self.assertIn(needle, block)
            self.assertLess(block.index(needle), block.index("task.wait(0.6)"))
        def reset(attrs):
            out = dict(attrs)
            out.update({"HG_Stance": "stand", "HG_Climb": False, "HG_StanceHeight": 0, "HG_StanceSpeed": 0,
                        "HG_StanceStamina": 0, "HG_ClimbPhase": "none", "HG_ClimbTop": 0, "HG_ParkourMode": "ground"})
            return out
        fresh = reset({"HG_Stance": "prone", "HG_Climb": True, "HG_StanceHeight": 1.0, "HG_StanceSpeed": 6.0,
                       "HG_StanceStamina": 0.75, "HG_ClimbPhase": "mantle", "HG_ClimbTop": 5.0, "HG_ParkourMode": "climb"})
        self.assertEqual("stand", fresh["HG_Stance"])
        self.assertEqual(0, fresh["HG_StanceHeight"])
        self.assertEqual("none", fresh["HG_ClimbPhase"])
        self.assertEqual("ground", fresh["HG_ParkourMode"])
        self.same_map_copy("client/PlayerMoves.luau")
        self.baseline_ok()

    def test_round12_playermoves_stepsprint_infinite_health(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        ss = self.section(m, "local function stepSprint(dt)", "local function press(on)")
        old = 'if not hum or not hum.Parent or (type(hum.Health) == "number" and not (hum.Health > 0)) or hum.Sit == true or hum.PlatformStand == true then'
        new = 'if hum and type(hum.Health) == "number" and math.abs(hum.Health) == math.huge then'
        self.assertIn(old, ss)
        self.assertIn(new, ss)
        self.assertLess(ss.index(old), ss.index(new))
        guard = ss[ss.index(new):]
        self.assertIn("active = false", guard[:400])
        self.assertIn('player:SetAttribute("HG_Sprint", false)', guard[:400])
        self.assertIn('player:SetAttribute("HG_SprintBurst", 0)', guard[:400])
        self.assertIn("return", guard[:400])
        def step_allowed(health):
            if isinstance(health, (int, float)) and (health != health or health <= 0 or abs(health) == math.inf):
                return False
            return True
        self.assertFalse(step_allowed(math.inf))
        self.assertFalse(step_allowed(float("nan")))
        self.assertFalse(step_allowed(0))
        self.assertTrue(step_allowed(50))
        self.same_map_copy("client/PlayerMoves.luau")
        self.baseline_ok()

    def test_round13_movefeel_left_arm_sprint_with_tool(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        arm = self.section(f, "local function armFrame(dt)", "RunService:BindToRenderStep")
        self.assertIn("local rightAllowed = not carriesTool and not ikActive", arm)
        self.assertIn('if player:GetAttribute("HG_Sprint") == true then', arm)
        self.assertNotIn('if rightAllowed and player:GetAttribute("HG_Sprint") == true then', arm)
        self.assertLess(arm.index("local rightAllowed = not carriesTool and not ikActive"), arm.index('if player:GetAttribute("HG_Sprint") == true then'))
        def arm_state(carries_tool, ik_active, sprint, speed, state):
            right_allowed = not carries_tool and not ik_active
            target = 1 if (sprint and speed >= 6 and state in ("Running", "Landed")) else 0
            return {"target": target, "left_write": target == 1, "right_write": right_allowed and target == 1}
        with_tool = arm_state(True, False, True, 26, "Running")
        self.assertEqual(1, with_tool["target"])
        self.assertTrue(with_tool["left_write"])
        self.assertFalse(with_tool["right_write"])
        with_ik = arm_state(False, True, True, 26, "Running")
        self.assertTrue(with_ik["left_write"])
        self.assertFalse(with_ik["right_write"])
        no_sprint = arm_state(True, False, False, 26, "Running")
        self.assertEqual(0, no_sprint["target"])
        self.same_map_copy("client/MoveFeel.luau")
        self.baseline_ok()

    def test_round14_moveposerunner_turn_infinite_dt(self) -> None:
        raw = (SRC / "client" / "MovePoseRunner.luau").read_text(encoding="utf-8")
        lines = raw.splitlines()
        self.assertEqual(735, len(lines))
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", lines[193].strip())
        self.assertEqual("MovePoseRunner.turn(runner, moveX, moveZ, dt)", lines[534].strip())
        self.assertEqual("MovePoseRunner.walkReverse(runner)", lines[535].strip())
        r = code(SRC / "client" / "MovePoseRunner.luau")
        turn = self.section(r, "function MovePoseRunner.turn(runner, moveX, moveZ, dt)", "function MovePoseRunner.walkReverse")
        self.assertIn("local humanoid = runner.humanoid; if type(dt) ~= \"number\" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end", turn)
        def safe_dt(dt):
            if not isinstance(dt, (int, float)) or dt != dt or dt < 0 or abs(dt) == math.inf:
                return 0
            return dt
        self.assertEqual(0, safe_dt(math.inf))
        self.assertAlmostEqual(1 / 60, safe_dt(1 / 60))
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    def test_round15_moveposerunner_tick_infinite_health(self) -> None:
        raw = (SRC / "client" / "MovePoseRunner.luau").read_text(encoding="utf-8")
        lines = raw.splitlines()
        self.assertEqual(735, len(lines))
        self.assertEqual("MovePoseRunner.turn(runner, moveX, moveZ, dt)", lines[534].strip())
        self.assertEqual("MovePoseRunner.walkReverse(runner)", lines[535].strip())
        r = code(SRC / "client" / "MovePoseRunner.luau")
        tick = self.section(r, "function MovePoseRunner.tick(runner, dt: number)", "function MovePoseRunner.clearTracks")
        base = 'if not humanoid or not humanoid.Parent or not root or not root.Parent or not (type(humanoid.Health) == "number" and humanoid.Health > 0)'
        self.assertIn(base, tick)
        full = base + ' or (type(humanoid.Health) == "number" and math.abs(humanoid.Health) == math.huge) then'
        self.assertIn(full, tick)
        def alive(health):
            if not isinstance(health, (int, float)) or health != health or health <= 0 or abs(health) == math.inf:
                return False
            return True
        self.assertFalse(alive(math.inf))
        self.assertFalse(alive(float("nan")))
        self.assertFalse(alive(0))
        self.assertTrue(alive(50))
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    def test_round16_movestride_capture_and_lastpos_finite(self) -> None:
        s = code(SRC / "client" / "MoveStride.luau")
        cap = self.section(s, "local function capture(character)", "local function publish(")
        self.assertIn("if not finiteVector(root.Position) then", cap)
        self.assertIn("return nil", cap[cap.index("if not finiteVector(root.Position) then"):cap.index("lastPos = root.Position")])
        self.assertLess(cap.index("if not finiteVector(root.Position) then"), cap.index("lastPos = root.Position"))
        frame = self.section(s, "local function frame(dt)", "local function pinHips")
        self.assertIn("local last = state.lastPos or here", frame)
        self.assertIn("if not finiteVector(last) then", frame)
        self.assertLess(frame.index("local last = state.lastPos or here"), frame.index("if not finiteVector(last) then"))
        after = frame[frame.index("if not finiteVector(last) then"):]
        self.assertIn("last = here", after[:200])
        self.assertIn("state.lastPos = here", after[:200])
        def finite(v):
            return all(isinstance(x, (int, float)) and x == x and abs(x) != math.inf for x in v)
        self.assertFalse(finite((float("nan"), 0, 0)))
        self.assertFalse(finite((0, math.inf, 0)))
        self.assertTrue(finite((1, 2, 3)))
        last = (float("nan"), 0, 0)
        here = (1.0, 2.0, 3.0)
        if not finite(last):
            last = here
        self.assertEqual(here, last)
        self.same_map_copy("client/MoveStride.luau")
        self.baseline_ok()

    def test_round17_moveclip_phasestep_overflow(self) -> None:
        c = code(SRC / "shared" / "MoveClip.luau")
        block = self.section(c, "function MoveClip.phaseStep(phase: number, dt: number, speed: number, name: string): number", "function MoveClip.pose(")
        self.assertIn("if step ~= step or math.abs(step) == math.huge then", block)
        self.assertIn("local nextPhase = (p0 + step) % 1", block)
        self.assertIn("if nextPhase ~= nextPhase or math.abs(nextPhase) == math.huge then", block)
        self.assertIn("return p0", block)
        def phase_step(p0, dt, speed, stride):
            if not isinstance(p0, (int, float)) or p0 != p0 or abs(p0) == math.inf:
                p0 = 0
            if not isinstance(dt, (int, float)) or dt != dt or abs(dt) == math.inf or dt < 0:
                dt = 0
            if not isinstance(speed, (int, float)) or speed != speed or abs(speed) == math.inf:
                speed = 0
            step = speed / stride * dt
            if step != step or abs(step) == math.inf:
                return p0
            nxt = (p0 + step) % 1
            if nxt != nxt or abs(nxt) == math.inf:
                return p0
            return nxt
        self.assertEqual(0.25, phase_step(0.25, 1e308, 1e308, 4.0))
        self.assertAlmostEqual(0.7, phase_step(0.25, 0.1, 18.0, 4.0))
        self.same_map_copy("shared/MoveClip.luau")
        self.baseline_ok()

    def test_round18_landing_landed_fallspeed_zero_fallback(self) -> None:
        l = code(SRC / "shared" / "Landing.luau")
        at = l.index("state.stateConnection = humanoid.StateChanged:Connect")
        block = l[at:l.index("state.diedConnection", at)]
        self.assertIn("local vy = tonumber(root.AssemblyLinearVelocity.Y) or 0; if vy ~= vy or math.abs(vy) == math.huge then vy = 0 end", block)
        self.assertIn("local fall = tonumber(state.fallSpeed) or 0; if fall ~= fall or math.abs(fall) == math.huge or fall <= 0 then fall = math.abs(vy) end", block)
        self.assertIn("Landing.landed(player, char, fall)", block)
        self.assertNotIn("local v = state.fallSpeed or math.abs(root.AssemblyLinearVelocity.Y)", block)
        def fall_value(saved, vy):
            if not isinstance(vy, (int, float)) or vy != vy or abs(vy) == math.inf:
                vy = 0
            if not isinstance(saved, (int, float)) or saved != saved or abs(saved) == math.inf or saved <= 0:
                saved = abs(vy)
            return saved
        self.assertEqual(45.0, fall_value(0, -45.0))
        self.assertEqual(30.0, fall_value(30.0, -45.0))
        self.assertEqual(12.0, fall_value(math.inf, -12.0))
        self.assertEqual(0.0, fall_value(float("nan"), float("nan")))
        self.same_map_copy("shared/Landing.luau")
        self.baseline_ok()

    def test_round19_footdust_crater_normal_position_finite(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        block = self.section(d, "local function showCrater", "local slot = craterSlots[index]")
        pos = "if position.X ~= position.X or position.Y ~= position.Y or position.Z ~= position.Z or math.abs(position.X) == math.huge or math.abs(position.Y) == math.huge or math.abs(position.Z) == math.huge then return false end"
        nor = "if normal.X ~= normal.X or normal.Y ~= normal.Y or normal.Z ~= normal.Z or math.abs(normal.X) == math.huge or math.abs(normal.Y) == math.huge or math.abs(normal.Z) == math.huge then return false end"
        self.assertIn(pos, block)
        self.assertIn(nor, block)
        self.assertIn("type(fallHeight) ~= \"number\" or fallHeight ~= fallHeight or math.abs(fallHeight) == math.huge or fallHeight < CRATER.minFall", block)
        self.assertLess(block.index(nor), block.index("normal.Y < math.cos(math.rad(CRATER.maxTiltDegrees))"))
        self.assertLess(block.index(pos), block.index("craterAt = craterAt % CRATER.slots + 1"))
        def crater_ok(fh, position, normal):
            if position is None or normal is None:
                return False
            if any(not isinstance(v, (int, float)) or v != v or abs(v) == math.inf for v in (*position, *normal)):
                return False
            if not isinstance(fh, (int, float)) or fh != fh or abs(fh) == math.inf or fh < 8.0:
                return False
            if normal[1] < math.cos(math.radians(60)):
                return False
            return True
        self.assertFalse(crater_ok(12.0, (0, 0, 0), (float("nan"), 1, 0)))
        self.assertFalse(crater_ok(12.0, (math.inf, 0, 0), (0, 1, 0)))
        self.assertFalse(crater_ok(float("nan"), (0, 0, 0), (0, 1, 0)))
        self.assertFalse(crater_ok(12.0, (0, 0, 0), (0, -1, 0)))
        self.assertTrue(crater_ok(12.0, (0, 0, 0), (0, 1, 0)))
        self.same_map_copy("client/FootDust.luau")
        self.baseline_ok()

    def test_round20_locomotion_pick_walkspeed_finite_closeout(self) -> None:
        l = code(SRC / "client" / "Locomotion.luau")
        pick = self.section(l, "local function pick(): string", "local function watch(char)")
        self.assertIn("local walkSpeed = tonumber(humanoid.WalkSpeed) or 0; if walkSpeed ~= walkSpeed or math.abs(walkSpeed) == math.huge or walkSpeed < 0 then walkSpeed = 0 end", pick)
        self.assertIn("or walkSpeed >= ((Config.sprintSpeed or 26) - 1))", pick)
        self.assertNotIn("or humanoid.WalkSpeed >= ((Config.sprintSpeed or 26) - 1))", pick)
        self.assertIn('local sprint = (mode ~= "crouch" and mode ~= "prone") and (player:GetAttribute("HG_Sprint") == true', pick)
        def label(sprint_attr, walk_speed, mode="ground"):
            if not isinstance(walk_speed, (int, float)) or walk_speed != walk_speed or abs(walk_speed) == math.inf or walk_speed < 0:
                walk_speed = 0
            sprint = mode not in ("crouch", "prone") and (sprint_attr or walk_speed >= 25)
            return "run" if sprint else "walk"
        self.assertEqual("walk", label(False, math.inf))
        self.assertEqual("walk", label(False, float("nan")))
        self.assertEqual("run", label(False, 26))
        self.assertEqual("run", label(True, float("nan")))
        self.assertEqual("walk", label(True, 26, "crouch"))
        self.same_map_copy("client/Locomotion.luau")
        self.baseline_ok()

        text = (ROOT / "docs" / "MOVEMENT-AUDIT-PASS21.md").read_text(encoding="utf-8")
        rounds = list(re.finditer(r"^### Round ([0-9]{2}) - .+$", text, re.M))
        self.assertEqual([f"{i:02d}" for i in range(1, 21)], [m.group(1) for m in rounds])
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label_text in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label_text, block, f"round {match.group(1)} misses {label_text}")
        for needle in ("closed on the repo side", "TEST ONLY", "no Studio Play", "Play frames", "BASELINE OK",
                       "R6", "C0", "Right Shoulder.Transform", "R15", "NaN", "3477", "full suite",
                       "docs/BUCK-HANDOFF.md", "docs/WHERE-WE-ARE.md", "MovePose", "MoveClip",
                       "Boofy", "HudLayout.luau", "Play checks", "pass 21", "idle", "walking", "sprinting",
                       "jumping", "crouch", "slide", "roll", "vault", "dash", "wall run", "backward", "strafe"):
            self.assertIn(needle, text)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        match = re.search(r"# ([0-9]+) tests, stdlib only", readme)
        self.assertIsNotNone(match)
        count = int(match.group(1))
        self.assertGreaterEqual(count, 3477)
        self.assertEqual(1, len(re.findall(r"^# [0-9]+ tests, stdlib only", readme, re.M)))
        ledger = (ROOT / "docs" / "PROOF-LEDGER.md").read_text(encoding="utf-8")
        rows = [line.split("|")[2].strip() for line in ledger.splitlines() if line.startswith("| movement pass 21 |")]
        for number in range(1, 21):
            self.assertTrue(f"{number:02d}" in rows or str(number) in rows, f"missing ledger row {number}")
        self.assertGreaterEqual(len(rows), 20)
        board = (ROOT / "BOARD-BUFFY.md").read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; movement audit pass 21", board.lower())
        handoff = (ROOT / "docs" / "BUCK-HANDOFF.md").read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 21", handoff)
        self.assertIn("closed", handoff.lower())
        self.assertIn("Central", handoff)
        where = (ROOT / "docs" / "WHERE-WE-ARE.md").read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 21", where)
        self.assertIn("closed", where.lower())
        self.assertIn("Central", where)
        feed = json.loads((ROOT / "projects" / "hidden-gems" / "progress.json").read_text(encoding="utf-8"))
        self.assertTrue(any("Movement audit pass 21" in row.get("title", "") for row in feed.get("features", [])))
        self.assertTrue(any("Movement audit pass 21" in note for note in feed.get("not_proven", [])))
        test_text = Path(__file__).read_text(encoding="utf-8")
        self.assertEqual(20, len(re.findall(r"^    def test_round[0-9]{2}_", test_text, re.M)))
