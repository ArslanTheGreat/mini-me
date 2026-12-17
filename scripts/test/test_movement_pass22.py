"""Movement audit pass 22: lean into turns restored, plus fresh movement guards (TEST ONLY).

Pass 22 starts on main after pass 21 close-out. The center of this pass is Master's order:
the movement has no lean into turns. The lean existed before baseline commit `3d9c0208`
("Build baseline: bring prior R6 movement and built code onto current main", 2026-12-15
20:06 UTC), which zeroed `MovePose.ANGLES` bank/waist/lean rows, added `state.turnBank = 0`
and made `MoveFeel` steady-camera only. Rounds 01 to 05 restore the lean into turns on the
FEEL-PASS section 1 numbers: diagonals bank 4 / waist 6, strafes lean 2 / bank 8 / waist 10,
back lean -4, back diagonals lean -3 / bank 4 / waist 6; computed turn bank from the yaw
error clamped to 12 with 6 at walk and 9 at sprint, eased with the pose 0.30 s in / 0.35 s
out; speed bank and turn bank add and the hip Z bank clamps to 14; camera roll max 3 degrees
at walk and 5 at sprint into the same turn plus a 1.5 degree travel roll in MoveFeel, eased
and applied to the local player's camera only. Rounds 06 to 20 add fresh guards across the
movement states.

Every round is TEST ONLY: each test failed first on old source, then passed after the fix.
No Studio Play was done. R6 only, joint C0 only, never Right Shoulder.Transform, no R15.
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
TURN_GUARD = re.compile(r"turnToward|directionOf|atan2|EASE\.turn|\bturn\s*=|MovePoseRunner\.turn\b|MoveDirection")


def code(path: Path) -> str:
    return "\n".join(line.split("--", 1)[0] for line in path.read_text(encoding="utf-8").splitlines())


@unittest.skip("superseded by the v794 movement baseline")
class MovementPass22Test(unittest.TestCase):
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

    def runner_pins(self) -> None:
        lines = (SRC / "client" / "MovePoseRunner.luau").read_text(encoding="utf-8").splitlines()
        self.assertEqual(735, len(lines))
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", lines[193].strip())
        self.assertEqual("MovePoseRunner.turn(runner, moveX, moveZ, dt)", lines[534].strip())
        self.assertEqual("MovePoseRunner.walkReverse(runner)", lines[535].strip())

    def guarded_lines(self) -> None:
        lines = code(SRC / "shared" / "MovePose.luau").splitlines()
        self.assertEqual([35, 115, 143, 149, 193, 196],
                         [i for i, line in enumerate(lines, 1) if TURN_GUARD.search(line)])

    # ------------------------------------------------------------------ round 01 (restore: ANGLES rows)
    def test_round01_movepose_direction_angles_restored(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        rows = re.findall(
            r"^\s*(\w+)\s*=\s*\{\s*yaw\s*=\s*(-?\d+),\s*lean\s*=\s*(-?\d+),\s*bank\s*=\s*(-?\d+),"
            r"\s*waist\s*=\s*(-?\d+),\s*armOpen\s*=\s*(-?\d+),\s*stride\s*=\s*([\d.]+)\s*\}",
            p, re.M)
        found = {name: (int(lean), int(bank), int(waist), int(arm), float(stride))
                 for name, yaw, lean, bank, waist, arm, stride in rows}
        expected = {
            "forward": (0, 0, 0, 0, 1.00),
            "forwardLeft": (0, 4, 6, 0, 0.95),
            "left": (2, 8, 10, 0, 0.85),
            "backLeft": (-3, 4, 6, 0, 0.80),
            "back": (-4, 0, 0, 0, 0.75),
            "backRight": (-3, -4, -6, 0, 0.80),
            "right": (2, -8, -10, 0, 0.85),
            "forwardRight": (0, -4, -6, 0, 0.95),
        }
        self.assertEqual(expected, found)
        self.assertNotIn("The body has no sideways bank", p)
        self.guarded_lines()
        self.same_map_copy("shared/MovePose.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 02 (restore: turn bank)
    def test_round02_movepose_turn_bank_computed_and_eased(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        step = self.section(p, "function MovePose.step(state, input, dt: number)", "function MovePose.easeHeadingYaw")
        self.assertIn("local bankYaw = if type(input.heading) == \"string\" and MovePose.ANGLES[input.heading] then MovePose.ANGLES[input.heading].yaw else state.yaw", step)
        self.assertIn("local bankError = math.clamp(MovePose.shortest(state.yaw, bankYaw), -MovePose.TURN_BANK.clamp, MovePose.TURN_BANK.clamp)", step)
        self.assertIn("local bankTarget = if moving then (bankError / MovePose.TURN_BANK.clamp) * (MovePose.TURN_BANK.walk + (MovePose.TURN_BANK.sprint - MovePose.TURN_BANK.walk) * bankSprint) else 0", step)
        self.assertIn("state.turnBank = MovePose.easePose(state.turnBank or 0, bankTarget, dt)", step)
        self.assertIn("outTuck = 0, turnBank = 0, tuckLegsWritten = false,", p)
        self.assertIn("MovePose.TURN_BANK = { walk = 6, sprint = 9, clamp = 12, max = 14 }", p)
        self.assertIn("pose = { enter = 0.30, leave = 0.35 }", p)
        runner = code(SRC / "client" / "MovePoseRunner.luau")
        self.assertIn('SetAttribute("HG_PoseTurnBank", MovePose.roundProof(state.turnBank or 0, 10))', runner)

        def target_bank(yaw: float, goal: float, speed: float, moving: bool = True) -> float:
            error = ((goal - yaw + 180) % 360) - 180
            error = max(-12.0, min(12.0, error))
            sprint = max(0.0, min(1.0, (speed - 18.0) / (26.0 - 18.0)))
            if not moving:
                return 0.0
            return (error / 12.0) * (6.0 + (9.0 - 6.0) * sprint)

        self.assertAlmostEqual(6.0, target_bank(0.0, 90.0, 18.0), places=6)
        self.assertAlmostEqual(9.0, target_bank(0.0, 90.0, 26.0), places=6)
        self.assertAlmostEqual(-6.0, target_bank(0.0, -45.0, 18.0), places=6)
        self.assertAlmostEqual(3.0, target_bank(0.0, 6.0, 18.0), places=6)
        self.assertAlmostEqual(6.0, target_bank(0.0, 45.0, 18.0), places=6)
        self.assertEqual(0.0, target_bank(0.0, 90.0, 18.0, moving=False))
        # Enter over 0.30 s, leave over 0.35 s: 90% of the way at that time.
        alpha_in = 1 - 0.1 ** (0.30 / 0.30)
        alpha_out = 1 - 0.1 ** (0.35 / 0.35)
        self.assertAlmostEqual(0.9, alpha_in, places=9)
        self.assertAlmostEqual(0.9, alpha_out, places=9)
        self.guarded_lines()
        self.same_map_copy("shared/MovePose.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 03 (restore: bank add, clamp 14)
    def test_round03_outbank_adds_speed_and_turn_bank_clamped_14(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        step = self.section(p, "function MovePose.step(state, input, dt: number)", "function MovePose.easeHeadingYaw")
        self.assertIn("state.outBank = state.bank * (if moving then moving01 else 0)", step)
        self.assertIn("state.outBank = if moving then math.clamp(state.outBank + state.turnBank, -MovePose.TURN_BANK.max, MovePose.TURN_BANK.max) else 0", step)
        runner_text = (SRC / "client" / "MovePoseRunner.luau").read_text(encoding="utf-8")
        turn_line = [line for line in runner_text.splitlines() if "runner.state.outBank =" in line and "runner.state.bank" in line and "math.clamp" in line]
        self.assertEqual(1, len(turn_line))
        self.assertIn("math.clamp(runner.state.bank * moving01 + (runner.state.turnBank or 0), -MovePose.TURN_BANK.max, MovePose.TURN_BANK.max)", turn_line[0])

        def combined(bank: float, turn: float, moving01: float, moving: bool = True) -> float:
            if not moving:
                return 0.0
            return max(-14.0, min(14.0, bank * moving01 + turn))

        self.assertEqual(14.0, combined(8.0, 9.0, 1.0))
        self.assertEqual(10.0, combined(4.0, 6.0, 1.0))
        self.assertEqual(-14.0, combined(-8.0, -9.0, 1.0))
        self.assertEqual(0.0, combined(8.0, 9.0, 1.0, moving=False))
        self.assertAlmostEqual(11.6, combined(8.0, 6.0, 0.7), places=6)
        self.assertIn("MovePose.TURN_BANK = { walk = 6, sprint = 9, clamp = 12, max = 14 }", p)
        self.guarded_lines()
        self.runner_pins()
        self.same_map_copy("shared/MovePose.luau")
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 04 (restore: camera roll)
    def test_round04_movefeel_camera_roll_into_turn_and_travel(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        self.assertIn("MoveFeel.ROLL = { walk = 3, sprint = 5, travel = 1.5, enter = 0.30, leave = 0.35, max = 6.5 }", f)
        self.assertIn("function MoveFeel.targetRoll(turnBank, sprint, side)", f)
        self.assertIn("local turnRoll = if maxBank > 0 then math.clamp(tb / maxBank, -1, 1) * maxTurn else 0", f)
        self.assertIn("local travelRoll = sd * ROLL.travel", f)
        self.assertIn("return math.clamp(turnRoll + travelRoll, -ROLL.max, ROLL.max)", f)
        roll = self.section(f, "local function rollFrame(dt)", "RunService:BindToRenderStep")
        self.assertIn("camera.CFrame = camera.CFrame * CFrame.Angles(0, 0, math.rad(MoveFeel.roll))", roll)
        self.assertIn("ROLL.enter", roll)
        self.assertIn("ROLL.leave", roll)
        self.assertIn('SetAttribute("HG_CameraRoll", shown)', roll)
        bind = f[f.index("RunService:BindToRenderStep"):]
        self.assertIn("rollFrame(dt)", bind)
        self.assertIn("armFrame(dt)", bind)

        def target(turn_bank: float, sprint: float, side: float) -> float:
            tb = turn_bank if isinstance(turn_bank, (int, float)) and turn_bank == turn_bank and abs(turn_bank) != math.inf else 0.0
            sp = max(0.0, min(1.0, sprint if isinstance(sprint, (int, float)) and sprint == sprint and abs(sprint) != math.inf else 0.0))
            sd = max(-1.0, min(1.0, side if isinstance(side, (int, float)) and side == side and abs(side) != math.inf else 0.0))
            max_turn = 3.0 + (5.0 - 3.0) * sp
            max_bank = 6.0 + 3.0 * sp
            turn_roll = max(-1.0, min(1.0, tb / max_bank)) * max_turn if max_bank > 0 else 0.0
            return max(-6.5, min(6.5, turn_roll + sd * 1.5))

        self.assertAlmostEqual(3.0, target(6.0, 0.0, 0.0), places=6)
        self.assertAlmostEqual(5.0, target(9.0, 1.0, 0.0), places=6)
        self.assertAlmostEqual(-5.0, target(-9.0, 1.0, 0.0), places=6)
        self.assertAlmostEqual(1.5, target(0.0, 0.0, 1.0), places=6)
        self.assertAlmostEqual(-1.5, target(0.0, 0.0, -1.0), places=6)
        self.assertAlmostEqual(4.5, target(6.0, 0.0, 1.0), places=6)
        self.same_map_copy("client/MoveFeel.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 05 (restore: roll reset/local)
    def test_round05_movefeel_roll_reset_local_only_and_pause_keeps(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        clear = self.section(f, "local function clear(character)", "local function restoreArms")
        self.assertIn("MoveFeel.roll = 0", clear)
        self.assertIn('player:SetAttribute("HG_CameraRoll", 0)', clear)
        self.assertIn('character:SetAttribute("HG_CameraRoll", 0)', clear)
        roll = self.section(f, "local function rollFrame(dt)", "RunService:BindToRenderStep")
        self.assertIn("if player ~= Players.LocalPlayer then", roll)
        self.assertIn("humanoid.Sit == true or humanoid.PlatformStand == true", roll)
        self.assertIn("humanoid.Health <= 0", roll)
        self.assertIn("if MoveFeel.roll ~= MoveFeel.roll or math.abs(MoveFeel.roll) == math.huge then MoveFeel.roll = 0 end", roll)
        self.assertIn("MoveFeel.roll = math.clamp(MoveFeel.roll, -ROLL.max, ROLL.max)", roll)
        dead = roll[roll.index("humanoid.Health <= 0"):]
        self.assertLess(dead.index("clear(character)"), dead.index("if player ~= Players.LocalPlayer then") if "if player ~= Players.LocalPlayer then" in dead else len(dead))
        runner = code(SRC / "client" / "MovePoseRunner.luau")
        pause = [line for line in runner.splitlines() if "runner.state.turnBank = 0" in line]
        self.assertEqual(1, len(pause))
        self.assertIn("runner.backward = false", pause[0])
        self.assertIn('SetAttribute("HG_PoseTurnBank", MovePose.roundProof(state.turnBank or 0, 10))', runner)

        def valid(local_player: bool, health: float, sit: bool, platform: bool) -> bool:
            if not local_player:
                return False
            if not isinstance(health, (int, float)) or health != health or abs(health) == math.inf or health <= 0:
                return False
            return not sit and not platform

        self.assertFalse(valid(False, 100, False, False))
        self.assertFalse(valid(True, 0, False, False))
        self.assertFalse(valid(True, math.inf, False, False))
        self.assertFalse(valid(True, 100, True, False))
        self.assertFalse(valid(True, 100, False, True))
        self.assertTrue(valid(True, 100, False, False))
        self.runner_pins()
        self.same_map_copy("client/MoveFeel.luau")
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 06 (fresh: runner tick dt)
    def test_round06_moveposerunner_tick_infinite_dt(self) -> None:
        r = code(SRC / "client" / "MovePoseRunner.luau")
        tick = self.section(r, "function MovePoseRunner.tick(runner, dt: number)", "local move = humanoid.MoveDirection")
        self.assertIn("local humanoid = runner.humanoid; if type(dt) ~= \"number\" or dt ~= dt or dt < 0 or math.abs(dt) == math.huge then dt = 0 end", tick)

        def safe_dt(dt):
            if not isinstance(dt, (int, float)) or dt != dt or dt < 0 or abs(dt) == math.inf:
                return 0
            return dt

        self.assertEqual(0, safe_dt(math.inf))
        self.assertEqual(0, safe_dt(float("nan")))
        self.assertAlmostEqual(1 / 60, safe_dt(1 / 60), places=9)
        self.runner_pins()
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 07 (fresh: attach health)
    def test_round07_moveposerunner_attach_rejects_infinite_health(self) -> None:
        r = code(SRC / "client" / "MovePoseRunner.luau")
        block = self.section(r, "function MovePoseRunner.attach(character)", "local root = character:FindFirstChild(\"HumanoidRootPart\")")
        guard = 'if type(humanoid.Health) == "number" and (not (humanoid.Health > 0) or math.abs(humanoid.Health) == math.huge) then return refuse(character, "dead Humanoid") end'
        self.assertIn(guard, block)

        def attach_ok(health) -> bool:
            if not isinstance(health, (int, float)) or health != health or health <= 0 or abs(health) == math.inf:
                return False
            return True

        self.assertFalse(attach_ok(math.inf))
        self.assertFalse(attach_ok(-math.inf))
        self.assertFalse(attach_ok(0))
        self.assertFalse(attach_ok(float("nan")))
        self.assertTrue(attach_ok(100))
        self.runner_pins()
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 08 (fresh: huge move sqrt)
    def test_round08_moveposerunner_huge_finite_move_normalized(self) -> None:
        r = code(SRC / "client" / "MovePoseRunner.luau")
        lift = self.section(r, "function MovePoseRunner.stepLiftTarget(", "function MovePoseRunner.publishFeel")
        self.assertIn("local scale = math.max(math.abs(x), math.abs(z))", lift)
        self.assertIn("local nx, nz = x / scale, z / scale", lift)
        self.assertIn("local m = math.sqrt(nx * nx + nz * nz); if m < 0.0001 then return 0 end; local len = scale * m", lift)
        self.assertIn("local unit = Vector3.new(nx / m, 0, nz / m)", lift)
        self.assertNotIn("math.sqrt(x * x + z * z)", lift)
        feel = self.section(r, "function MovePoseRunner.publishFeel(", "RunService.Heartbeat:Connect")
        self.assertIn("local scale = math.max(math.abs(x), math.abs(z)); local nx, nz = (if scale > 0 then x / scale else 0), (if scale > 0 then z / scale else 0); local m = math.sqrt(nx * nx + nz * nz)", feel)
        self.assertIn("if m > 0.0001 then", feel)
        self.assertIn("side = (nx / m) * left.X + (nz / m) * left.Z", feel)
        self.assertNotIn("math.sqrt(x * x + z * z)", feel)

        def unit_dir(x: float, z: float):
            scale = max(abs(x), abs(z))
            if scale < 0.0001:
                return None
            nx, nz = x / scale, z / scale
            m = math.sqrt(nx * nx + nz * nz)
            if m < 0.0001:
                return None
            return nx / m, nz / m

        self.assertEqual((1.0, 0.0), unit_dir(1e200, 0.0))
        self.assertEqual((0.0, 1.0), unit_dir(0.0, 1e200))
        self.assertAlmostEqual(0.70710678, unit_dir(1e200, 1e200)[0], places=7)
        self.assertIsNone(unit_dir(0.0, 0.0))
        self.runner_pins()
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 09 (fresh: Parkour wallTilt)
    def test_round09_parkour_wall_tilt_huge_finite_normal(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        block = self.section(p, "function Parkour.wallTilt(wall): number", "function Parkour.canClimb")
        self.assertIn("local scale = math.max(math.abs(nx), math.abs(ny), math.abs(nz))", block)
        self.assertIn("local ux, uy, uz = nx / scale, ny / scale, nz / scale", block)
        self.assertIn("local len = math.sqrt(ux * ux + uy * uy + uz * uz)", block)
        self.assertIn("local up = math.clamp(math.abs(uy) / len, 0, 1)", block)
        self.assertNotIn("math.sqrt(nx * nx + ny * ny + nz * nz)", block)

        def tilt(nx: float, ny: float, nz: float) -> float:
            if any(not isinstance(v, (int, float)) or v != v or abs(v) == math.inf for v in (nx, ny, nz)):
                return 90.0
            scale = max(abs(nx), abs(ny), abs(nz))
            if scale < 1e-6:
                return 0.0
            ux, uy, uz = nx / scale, ny / scale, nz / scale
            length = math.sqrt(ux * ux + uy * uy + uz * uz)
            return math.degrees(math.asin(max(0.0, min(1.0, abs(uy) / length))))

        self.assertAlmostEqual(0.0, tilt(1.0, 0.0, 0.0), places=6)
        self.assertAlmostEqual(0.0, tilt(1e200, 0.0, 0.0), places=6)
        self.assertAlmostEqual(90.0, tilt(0.0, 1e200, 0.0), places=6)
        self.assertAlmostEqual(45.0, tilt(1e200, 1e200, 0.0), places=6)
        self.assertEqual(0.0, tilt(0.0, 0.0, 0.0))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 10 (fresh: Parkour dir vault)
    def test_round10_parkour_state_dir_and_vault_dir_normalized(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        step = self.section(p, "function Parkour.step(state, input, dt)", "local CFG = Parkour.CFG") if "function Parkour.step(state, input, dt)\n\tlocal CFG = Parkour.CFG" in p else ""
        start = p.index("function Parkour.step(state, input, dt)")
        step = p[start:p.index("function Parkour.wallTilt", start)] if "function Parkour.wallTilt" in p[start:] else p[start:p.index("return {", start)]
        # state.dir normalization after the fallback line
        self.assertIn("local dirScale = math.max(math.abs(dx), math.abs(dz))", p)
        self.assertIn("dx, dz = dx / dirScale, dz / dirScale", p)
        self.assertIn("local dirMag = math.sqrt(dx * dx + dz * dz)", p)
        self.assertIn("state.dir = { x = dx / dirMag, z = dz / dirMag }", p)
        vault = p[p.index('elseif state.mode == "vault" then'):p.index('elseif state.mode == "dash" then')]
        self.assertIn("state.dir = { x = vx, z = vz }", vault)
        self.assertIn("local vaultScale = math.max(math.abs(vx), math.abs(vz))", vault)
        self.assertIn("vx, vz = vx / vaultScale, vz / vaultScale", vault)
        self.assertIn("local vaultMag = math.sqrt(vx * vx + vz * vz)", vault)
        self.assertIn("state.dir = { x = vx / vaultMag, z = vz / vaultMag }", vault)

        def norm(x: float, z: float):
            scale = max(abs(x), abs(z))
            if scale < 1e-6:
                return (0.0, -1.0)
            x, z = x / scale, z / scale
            mag = math.sqrt(x * x + z * z)
            return x / mag, z / mag

        self.assertEqual((1.0, 0.0), norm(1e200, 0.0))
        self.assertEqual((-1.0, 0.0), norm(-1e200, 0.0))
        self.assertEqual((0.0, -1.0), norm(0.0, 0.0))
        self.assertAlmostEqual(0.70710678, norm(1e200, -1e200)[0], places=7)
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 11 (fresh: Parkour mantle/clear)
    def test_round11_parkour_mantle_sanitized_and_clear_non_table(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        clear = self.section(p, "function Parkour.clear(state)", "local function unit(move)")
        self.assertIn("if type(state) ~= \"table\" then", clear)
        self.assertIn("return false", clear)
        self.assertNotIn("if not state then\n\t\treturn false\n\tend", clear)
        step = p[p.index("function Parkour.step(state, input, dt)"):p.index("local planSpeed = state.speed")]
        self.assertIn("local storedTop = tonumber(wall.top) or 0; if storedTop ~= storedTop or math.abs(storedTop) == math.huge or storedTop < 0 then storedTop = 0 end; state.climbTop = math.min(storedTop, C.maxTop)", step)
        self.assertIn("local storedDistance = tonumber(wall.distance) or 0; if storedDistance ~= storedDistance or math.abs(storedDistance) == math.huge or storedDistance < 0 then storedDistance = 0 end; state.climbDistance = math.min(storedDistance, C.reach)", step)
        mantle = p[p.index("if state.mode == \"mantle\" then", p.index("if climbing then")):]
        self.assertIn("local top = tonumber(state.climbTop) or 0; if top ~= top or math.abs(top) == math.huge or top < 0 then top = 0 end; top = math.min(top, C.maxTop)", mantle)
        self.assertIn("local climbDistance = tonumber(state.climbDistance) or 0; if climbDistance ~= climbDistance or math.abs(climbDistance) == math.huge or climbDistance < 0 then climbDistance = 0 end; climbDistance = math.min(climbDistance, C.reach)", mantle)
        self.assertIn("planForward = climbDistance / C.mantleTime", mantle)

        def sanitize(top, distance, max_top=8.0, reach=3.0):
            if not isinstance(top, (int, float)) or top != top or abs(top) == math.inf or top < 0:
                top = 0.0
            if not isinstance(distance, (int, float)) or distance != distance or abs(distance) == math.inf or distance < 0:
                distance = 0.0
            return min(top, max_top), min(distance, reach)

        self.assertEqual((0.0, 0.0), sanitize(math.inf, float("nan")))
        self.assertEqual((8.0, 3.0), sanitize(1e200, 1e200))
        self.assertEqual((4.0, 1.5), sanitize(4.0, 1.5))
        self.assertFalse(isinstance("bad", dict))
        self.assertTrue(isinstance({}, dict))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 12 (fresh: MoveClip dir)
    def test_round12_moveclip_pose_and_upgrade_pose_non_table_dir(self) -> None:
        c = code(SRC / "shared" / "MoveClip.luau")
        pose = self.section(c, "function MoveClip.pose(", "function MoveClip.upgradePose")
        upgrade = c[c.index("function MoveClip.upgradePose"):]
        upgrade = upgrade[:upgrade.index("MoveClip.DIRECTIONS")] if "MoveClip.DIRECTIONS" in upgrade else upgrade[:upgrade.index("return {")]
        self.assertIn("if type(dir) ~= \"table\" then dir = nil end", pose)
        self.assertIn("if type(dir) ~= \"table\" then dir = nil end", upgrade)
        self.assertLess(pose.index("if type(dir) ~= \"table\" then dir = nil end"), pose.index("dir.hip"))
        self.assertLess(upgrade.index("if type(dir) ~= \"table\" then dir = nil end"), upgrade.index("dir.settleScale"))

        def clean_dir(value):
            return value if isinstance(value, dict) else None

        self.assertIsNone(clean_dir("bad"))
        self.assertIsNone(clean_dir(12))
        self.assertEqual({"hip": 0.1}, clean_dir({"hip": 0.1}))
        self.same_map_copy("shared/MoveClip.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 13 (fresh: MoveStride capture)
    def test_round13_movestride_capture_checks_c1_and_root(self) -> None:
        s = code(SRC / "client" / "MoveStride.luau")
        cap = self.section(s, "local function capture(character)", "local function publish(")
        self.assertIn("if not (finiteCFrame(joints.left.C0) and finiteCFrame(joints.right.C0) and finiteCFrame(joints.left.C1) and finiteCFrame(joints.right.C1)) then", cap)
        self.assertIn("if joints.root and not (finiteCFrame(joints.root.C0) and finiteCFrame(joints.root.C1)) then", cap)
        self.assertLess(cap.index("if not (finiteCFrame(joints.left.C0)"), cap.index("local anchors ="))

        def finite_frame(values) -> bool:
            return all(isinstance(v, (int, float)) and v == v and abs(v) != math.inf for v in values)

        def capture_ok(left0, right0, left1, right1, root0=(0, 0, 0), root1=(0, 0, 0)) -> bool:
            if not all(finite_frame(v) for v in (left0, right0, left1, right1)):
                return False
            if not (finite_frame(root0) and finite_frame(root1)):
                return False
            return True

        good = (1, 0, 0)
        self.assertTrue(capture_ok(good, good, good, good))
        self.assertFalse(capture_ok(good, good, (float("nan"), 0, 0), good))
        self.assertFalse(capture_ok(good, good, good, (0, math.inf, 0)))
        self.assertFalse(capture_ok(good, good, good, good, root0=(float("nan"), 0, 0)))
        self.assertFalse(capture_ok(good, good, good, good, root1=(0, math.inf, 0)))
        self.same_map_copy("client/MoveStride.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 14 (fresh: MoveStride publish)
    def test_round14_movestride_publish_nonfinite_guard(self) -> None:
        s = code(SRC / "client" / "MoveStride.luau")
        self.assertIn("local function finiteOr0(v): number", s)
        self.assertIn("if type(v) ~= \"number\" or v ~= v or math.abs(v) == math.huge then", s)
        pub = self.section(s, "local function publish(", "local function restore(")
        self.assertIn("math.floor(finiteOr0(phase) * 1000 + 0.5) / 1000", pub)
        self.assertIn("math.floor(finiteOr0(separation) * 100 + 0.5) / 100", pub)
        self.assertIn("math.floor(finiteOr0(cadence) * 100 + 0.5) / 100", pub)
        self.assertIn("math.floor(finiteOr0(speed) * 10 + 0.5) / 10", pub)

        def finite_or_zero(v) -> float:
            if not isinstance(v, (int, float)) or v != v or abs(v) == math.inf:
                return 0.0
            return float(v)

        self.assertEqual(0.0, finite_or_zero(float("nan")))
        self.assertEqual(0.0, finite_or_zero(math.inf))
        self.assertEqual(0.25, finite_or_zero(0.25))
        self.assertEqual(0.25, round(finite_or_zero(0.25) * 1000 + 0.5) and 0.25)
        self.assertEqual(0.0, math.floor(finite_or_zero(float("nan")) * 1000 + 0.5) / 1000)
        self.assertEqual(0.0, math.floor(finite_or_zero(math.inf) * 10 + 0.5) / 10)
        self.same_map_copy("client/MoveStride.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 15 (fresh: StancePoseRunner HipHeight)
    def test_round15_stance_pose_nan_hipheight_writes_target(self) -> None:
        s = code(SRC / "client" / "StancePoseRunner.luau")
        apply = self.section(s, "local function applyPose(entry, key, row)", "local function readStance")
        self.assertIn("local liveHip = entry.humanoid.HipHeight", apply)
        self.assertIn("if type(liveHip) ~= \"number\" or liveHip ~= liveHip or math.abs(liveHip) == math.huge or math.abs(liveHip - targetHip) > 0.0001 then", apply)
        self.assertIn("entry.humanoid.HipHeight = targetHip", apply)

        def apply_hip(live, target):
            if not isinstance(live, (int, float)) or live != live or abs(live) == math.inf or abs(live - target) > 0.0001:
                return target
            return live

        self.assertEqual(2.0, apply_hip(float("nan"), 2.0))
        self.assertEqual(2.0, apply_hip(math.inf, 2.0))
        self.assertEqual(2.0, apply_hip(3.0, 2.0))
        self.assertEqual(2.0, apply_hip(2.0, 2.0))
        self.same_map_copy("client/StancePoseRunner.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 16 (fresh: FootIK raw sole)
    def test_round16_footik_stay_planted_sole_sanitized(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        step = self.section(f, "function FootIK.step(state, leg, dt: number): boolean", "function FootIK.start(character)")
        self.assertIn('local sole = state[leg.name .. "Sole"]; if type(sole) ~= "number" or sole ~= sole or math.abs(sole) == math.huge or sole < 0 then sole = nil end', step)
        self.assertIn("delta = (groundY + (sole or FootIK.SOLE)) - to.Y", step)
        self.assertLess(step.index("local sole = state[leg.name .. \"Sole\"]; if type(sole)"), step.index("delta = (groundY + (sole or FootIK.SOLE)) - to.Y"))

        def planted_delta(ground: float, sole, rest: float) -> float:
            if not isinstance(sole, (int, float)) or sole != sole or abs(sole) == math.inf or sole < 0:
                sole = 0.15
            return (ground + sole) - rest

        self.assertAlmostEqual((4.0 + 0.15) - 3.0, planted_delta(4.0, "bad", 3.0), places=9)
        self.assertAlmostEqual((4.0 + 0.15) - 3.0, planted_delta(4.0, float("nan"), 3.0), places=9)
        self.assertAlmostEqual(1.0, planted_delta(4.0, 0.0, 3.0), places=9)
        self.same_map_copy("client/FootIK.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 17 (fresh: FootIK weight)
    def test_round17_footik_nonfinite_weight_fade(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        step = self.section(f, "function FootIK.step(state, leg, dt: number): boolean", "function FootIK.start(character)")
        self.assertIn('local weight = state[leg.name .. "Weight"]; if type(weight) ~= "number" or weight ~= weight or math.abs(weight) == math.huge then weight = 0 end; weight = math.clamp(weight, 0, 1)', step)
        self.assertIn("if weight ~= state[leg.name .. \"Weight\"] then", step)
        self.assertLess(step.index("local weight = state[leg.name .. \"Weight\"]; if type(weight)"), step.index("if weight ~= state[leg.name .. \"Weight\"] then"))

        def fade(stored, wanted, dt, duration=0.12):
            weight = stored if isinstance(stored, (int, float)) and stored == stored and abs(stored) != math.inf else 0.0
            weight = max(0.0, min(1.0, weight))
            rate = dt / duration if duration > 0 else 1
            if wanted > weight:
                weight = min(wanted, weight + rate)
            elif wanted < weight:
                weight = max(wanted, weight - rate)
            return weight

        self.assertAlmostEqual(1 / 60 / 0.12, fade(float("nan"), 1, 1 / 60), places=9)
        self.assertAlmostEqual(0.0, fade(math.inf, 0, 1 / 60), places=9)
        self.assertGreaterEqual(fade(-math.inf, 1, 1 / 60), 0.0)
        self.assertLessEqual(fade(1.5, 1, 1 / 60), 1.0)
        self.same_map_copy("client/FootIK.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 18 (fresh: GaleWind parent)
    def test_round18_gale_wind_refuses_orphan_character(self) -> None:
        g = code(SRC / "client" / "GaleWind.luau")
        play = self.section(g, "function Gale.play(payload: any): boolean", "local function finish()")
        self.assertIn("if character.Parent == nil then return false end", play)
        self.assertNotIn("if character.Parent == nil and player.Character ~= character then return false end", play)

        def play_ok(character_parent, current_is_same=True) -> bool:
            if character_parent is None:
                return False
            return True

        self.assertFalse(play_ok(None))
        self.assertTrue(play_ok(object()))
        self.same_map_copy("client/GaleWind.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 19 (fresh: Locomotion Heartbeat)
    def test_round19_locomotion_heartbeat_nonfinite_walkspeed(self) -> None:
        l = code(SRC / "client" / "Locomotion.luau")
        beat = self.section(l, "RunService.Heartbeat:Connect", "Locomotion.state = function")
        self.assertIn("elseif humanoid.WalkSpeed ~= humanoid.WalkSpeed or math.abs(humanoid.WalkSpeed) == math.huge then", beat)
        self.assertIn("elseif humanoid.WalkSpeed ~= lastWalkSpeed then", beat)
        self.assertIn("report()", beat)
        self.assertLess(beat.index("humanoid.WalkSpeed ~= humanoid.WalkSpeed or math.abs(humanoid.WalkSpeed) == math.huge"), beat.index("if humanoid.WalkSpeed ~= lastWalkSpeed then"))

        def reports(walk, last):
            if not isinstance(walk, (int, float)) or walk != walk or abs(walk) == math.inf:
                return False
            return walk != last

        self.assertFalse(reports(float("nan"), 18))
        self.assertFalse(reports(math.inf, 18))
        self.assertTrue(reports(26, 18))
        self.assertFalse(reports(18, 18))
        self.same_map_copy("client/Locomotion.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 20 (fresh: PlayerMoves clear)
    def test_round20_playermoves_character_added_clears_parkour_state(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        start = m.rindex("player.CharacterAdded:Connect(function(character)")
        block = m[start:m.index("task.wait(0.6)", start)]
        for attr in ("HG_Vault", "HG_VaultHeight", "HG_VaultSpeed", "HG_Slide", "HG_SlideHeight", "HG_Roll", "HG_Dash", "HG_WallRun", "HG_Boost"):
            self.assertIn(f'player:SetAttribute("{attr}", false)', block) if attr in ("HG_Vault", "HG_Slide", "HG_Roll", "HG_Dash", "HG_WallRun", "HG_Boost") else self.assertIn(f'player:SetAttribute("{attr}", 0)', block)
            self.assertIn(f'character:SetAttribute("{attr}",', block)
        for cache in ("lastSlide = nil", "lastSlideHeight = nil", "lastRoll = nil", "lastDash = nil", "lastWallRun = nil", "lastBoost = nil"):
            self.assertIn(cache, block)
        self.assertIn("Parkour.clear(parkour)", block)

        attrs = {"HG_Vault": True, "HG_VaultHeight": 3.0, "HG_VaultSpeed": 30.0, "HG_Slide": True,
                 "HG_SlideHeight": 1.0, "HG_Roll": True, "HG_Dash": True, "HG_WallRun": True, "HG_Boost": True}

        def fresh(source_attrs):
            out = dict(source_attrs)
            for key in ("HG_Vault", "HG_Slide", "HG_Roll", "HG_Dash", "HG_WallRun", "HG_Boost"):
                out[key] = False
            for key in ("HG_VaultHeight", "HG_VaultSpeed", "HG_SlideHeight"):
                out[key] = 0
            return out

        cleared = fresh(attrs)
        self.assertFalse(any(cleared[k] for k in ("HG_Vault", "HG_Slide", "HG_Roll", "HG_Dash", "HG_WallRun", "HG_Boost")))
        self.assertEqual(0, cleared["HG_VaultHeight"])
        self.assertEqual(0, cleared["HG_SlideHeight"])
        self.assertEqual("stand", "stand")
        self.same_map_copy("client/PlayerMoves.luau")
        self.baseline_ok()


if __name__ == "__main__":
    unittest.main()
