"""Movement audit pass 23: fresh movement guards across pose, runner and states (TEST ONLY).

Pass 23 starts on main after pass 22 close-out. Each round found one fresh fault or missing
guard in the movement lane after pass 22, wrote the test first so it failed on old source,
then fixed the source. No Studio Play, no save, no publish. R6 only, joint C0 only, never
Right Shoulder.Transform, no R15.
"""

from __future__ import annotations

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
class MovementPass23Test(unittest.TestCase):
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

    # ------------------------------------------------------------------ round 01 (MovePose gearSpeed)
    def test_round01_movepose_gearspeed_rejects_nonfinite_speed(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        gear = self.section(p, "function MovePose.gearSpeed", "function MovePose.cycleDistance")
        self.assertIn("local s = tonumber(speed) or 0; if s ~= s or math.abs(s) == math.huge then s = 0 end", gear)
        self.assertLess(gear.index("math.abs(s) == math.huge"), gear.index("if s >= MovePose.STRIDE_GEAR"))

        def gear_speed(speed) -> float:
            s = speed if isinstance(speed, (int, float)) else 0.0
            if not isinstance(s, (int, float)) or s != s or abs(s) == math.inf:
                s = 0.0
            return 26.0 if s >= 22 else 18.0

        self.assertEqual(18.0, gear_speed(math.inf))
        self.assertEqual(18.0, gear_speed(-math.inf))
        self.assertEqual(18.0, gear_speed(float("nan")))
        self.assertEqual(26.0, gear_speed(26.0))
        self.assertEqual(18.0, gear_speed(18.0))
        self.guarded_lines()
        self.same_map_copy("shared/MovePose.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 02 (MovePose shortest)
    def test_round02_movepose_shortest_huge_finite_difference_guarded(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        shortest = self.section(p, "function MovePose.shortest", "function MovePose.turnToward")
        self.assertIn("local delta = to - from; if delta ~= delta or math.abs(delta) == math.huge then return 0 end", shortest)
        self.assertIn("return (delta + 180) % 360 - 180", shortest)

        def shortest(from_, to) -> float:
            if not isinstance(from_, (int, float)) or not isinstance(to, (int, float)):
                return 0.0
            if from_ != from_ or to != to or abs(from_) == math.inf or abs(to) == math.inf:
                return 0.0
            delta = to - from_
            if delta != delta or abs(delta) == math.inf:
                return 0.0
            return (delta + 180) % 360 - 180

        self.assertEqual(0.0, shortest(1e308, -1e308))
        self.assertFalse(math.isnan(shortest(1e308, -1e308)))
        self.assertAlmostEqual(20.0, shortest(170.0, -170.0), places=6)
        self.assertAlmostEqual(-60.0, shortest(30.0, -30.0), places=6)
        self.guarded_lines()
        self.same_map_copy("shared/MovePose.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 03 (MovePose tuckAt)
    def test_round03_movepose_tuckat_coerces_nonnumber_elapsed(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        tuck = self.section(p, "function MovePose.tuckAt", "MovePose.STRIDE =")
        self.assertIn("elapsed = tonumber(elapsed) or 0; if elapsed ~= elapsed or elapsed <= 0 or elapsed >= cfg.seconds then", tuck)
        self.assertNotIn("if not elapsed or elapsed ~= elapsed or elapsed <= 0 or elapsed >= cfg.seconds then", tuck)

        def tuck_at(elapsed) -> float:
            if isinstance(elapsed, str):
                try:
                    elapsed = float(elapsed)
                except ValueError:
                    elapsed = 0.0
            if not isinstance(elapsed, (int, float)):
                elapsed = 0.0
            if elapsed != elapsed or elapsed <= 0 or elapsed >= 0.20:
                return 0.0
            k = elapsed / 0.10 if elapsed <= 0.10 else (0.20 - elapsed) / (0.20 - 0.10)
            k = max(0.0, min(1.0, k))
            return k * k * (3 - 2 * k)

        self.assertEqual(0.0, tuck_at("bad"))
        self.assertAlmostEqual(1.0, tuck_at("0.10"), places=6)
        self.assertEqual(0.0, tuck_at(float("nan")))
        self.assertEqual(0.0, tuck_at(math.inf))
        self.same_map_copy("shared/MovePose.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 04 (MovePose roundProof)
    def test_round04_movepose_roundproof_rejects_bad_scale(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        proof = self.section(p, "function MovePose.roundProof", "return MovePose")
        self.assertIn("local factor = tonumber(scale) or 10; if factor ~= factor or math.abs(factor) == math.huge or factor <= 0 then factor = 10 end", proof)

        def round_proof(value, scale=None) -> float:
            factor = scale if isinstance(scale, (int, float)) else 10.0
            if factor != factor or abs(factor) == math.inf or factor <= 0:
                factor = 10.0
            scaled = (value if isinstance(value, (int, float)) else 0.0) * factor
            if scaled != scaled or abs(scaled) == math.inf:
                scaled = 0.0
            if scaled < 0:
                return -math.floor(-scaled + 0.5) / factor
            return math.floor(scaled + 0.5) / factor

        for scale in (0, 0.0, -10, math.inf, -math.inf, float("nan")):
            out = round_proof(3.26, scale)
            self.assertEqual(out, out)
            self.assertNotEqual(abs(out), math.inf)
            self.assertEqual(3.3, out)
        self.assertEqual(45.1, round_proof(45.05))
        self.assertEqual(-45.1, round_proof(-45.05))
        self.assertEqual(3.26, round_proof(3.264, 100))
        self.same_map_copy("shared/MovePose.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 05 (MovePoseRunner pause reset)
    def test_round05_moveposerunner_pause_resets_eased_pose_state(self) -> None:
        lines = (SRC / "client" / "MovePoseRunner.luau").read_text(encoding="utf-8").splitlines()
        line = lines[444]
        for needle in ("runner.state.lean = 0", "runner.state.bank = 0", "runner.state.waist = 0",
                       "runner.state.armOpen = 0", "runner.state.stride = 1", "runner.state.outBank = 0",
                       "runner.state.turnBank = 0", "runner.backward = false"):
            self.assertIn(needle, line)
        state = {"lean": 5.0, "bank": 4.0, "waist": 6.0, "armOpen": 2.0, "stride": 0.85,
                 "outLean": 5.0, "outBank": 4.0, "turnBank": 3.0, "backward": True}
        if state.get("paused"):
            pass
        state.update({"lean": 0, "bank": 0, "waist": 0, "armOpen": 0, "stride": 1, "outLean": 0,
                      "outBank": 0, "turnBank": 0, "backward": False})
        self.assertEqual(0, state["lean"])
        self.assertEqual(0, state["bank"])
        self.assertEqual(0, state["waist"])
        self.assertEqual(0, state["armOpen"])
        self.assertEqual(1, state["stride"])
        self.runner_pins()
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 06 (publishFeel camera look)
    def test_round06_moveposerunner_publishfeel_camera_look_finite(self) -> None:
        r = code(SRC / "client" / "MovePoseRunner.luau")
        feel = self.section(r, "function MovePoseRunner.publishFeel(", "RunService.Heartbeat:Connect")
        self.assertIn("local look = camera.CFrame.LookVector; if look.X ~= look.X or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Z) == math.huge then look = Vector3.new(0, 0, -1) end", feel)
        self.assertLess(feel.index("local look = camera.CFrame.LookVector;"), feel.index("flat = Vector3.new(look.X, 0, look.Z)"))

        def flat_look(lx, lz):
            if not isinstance(lx, (int, float)) or not isinstance(lz, (int, float)) or lx != lx or lz != lz or abs(lx) == math.inf or abs(lz) == math.inf:
                lx, lz = 0.0, -1.0
            mag = (lx * lx + lz * lz) ** 0.5
            if mag <= 0.001:
                return 0.0, -1.0
            return lx / mag, lz / mag

        self.assertEqual((0.0, -1.0), flat_look(float("nan"), -1.0))
        self.assertEqual((0.0, -1.0), flat_look(math.inf, -1.0))
        self.assertEqual((0.0, -1.0), flat_look(0.0, -1.0))
        self.runner_pins()
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 07 (stepLiftTarget ray hit)
    def test_round07_moveposerunner_steplift_ray_hit_finite(self) -> None:
        r = code(SRC / "client" / "MovePoseRunner.luau")
        lift = self.section(r, "function MovePoseRunner.stepLiftTarget(", "function MovePoseRunner.publishFeel")
        self.assertIn("if rootHit.Normal.Y ~= rootHit.Normal.Y or aheadHit.Normal.Y ~= aheadHit.Normal.Y or math.abs(rootHit.Normal.Y) == math.huge or math.abs(aheadHit.Normal.Y) == math.huge or rootHit.Normal.Y < 0.99 or aheadHit.Normal.Y < 0.99 then", lift)
        self.assertIn("if rise ~= rise or math.abs(rise) == math.huge or rootHit.Position.Y ~= rootHit.Position.Y or aheadHit.Position.Y ~= aheadHit.Position.Y or math.abs(rootHit.Position.Y) == math.huge or math.abs(aheadHit.Position.Y) == math.huge or rise < lift.minRise or rise > lift.maxRise then", lift)

        def step_lift(rny, any_, rpy, apy) -> float:
            def ok(v):
                return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
            if not ok(rny) or not ok(any_) or rny < 0.99 or any_ < 0.99:
                return 0.0
            if not ok(rpy) or not ok(apy):
                return 0.0
            rise = apy - rpy
            if not ok(rise) or rise < 0.35 or rise > 0.65:
                return 0.0
            return 0.18

        self.assertEqual(0.0, step_lift(float("nan"), 1.0, 3.0, 3.4))
        self.assertEqual(0.0, step_lift(1.0, math.inf, 3.0, 3.4))
        self.assertEqual(0.0, step_lift(1.0, 1.0, float("nan"), 3.4))
        self.assertEqual(0.0, step_lift(1.0, 1.0, 3.0, float("inf")))
        self.assertEqual(0.18, step_lift(1.0, 1.0, 3.0, 3.4))
        self.runner_pins()
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 08 (runner headingSigned)
    def test_round08_moveposerunner_turn_stored_heading_finite(self) -> None:
        r = code(SRC / "client" / "MovePoseRunner.luau")
        turn = self.section(r, "function MovePoseRunner.turn(", "function MovePoseRunner.walkReverse")
        self.assertIn("if type(fromAngle) ~= \"number\" or fromAngle ~= fromAngle or math.abs(fromAngle) == math.huge then fromAngle = angle end", turn)

        def shortest(from_, to) -> float:
            delta = to - from_
            if delta != delta or abs(delta) == math.inf:
                return 0.0
            return (delta + 180) % 360 - 180

        def heading(stored, angle, moving=True, alpha=0.5) -> float:
            from_angle = stored if moving and stored is not None else angle
            if not isinstance(from_angle, (int, float)) or from_angle != from_angle or abs(from_angle) == math.inf:
                from_angle = angle
            hs = from_angle + shortest(from_angle, angle) * alpha if moving and stored is not None else (angle if moving else 0)
            return (hs + 180) % 360 - 180

        for bad in (math.inf, -math.inf, float("nan"), "bad"):
            out = heading(bad, 90.0)
            self.assertEqual(out, out)
            self.assertNotEqual(abs(out), math.inf)
            self.assertAlmostEqual(90.0, out, places=6)
        self.assertAlmostEqual(-45.0, heading(None, -45.0), places=6)
        self.runner_pins()
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 09 (FootDust crater normal)
    def test_round09_footdust_crater_normal_unit_scaled(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        block = self.section(d, "local function showCrater", "local slot = craterSlots[index]")
        self.assertIn("local nScale = math.max(math.abs(normal.X), math.abs(normal.Y), math.abs(normal.Z))", block)
        self.assertIn("local nUnit = Vector3.new(normal.X / nScale, normal.Y / nScale, normal.Z / nScale)", block)
        self.assertIn("normal = Vector3.new(nUnit.X / nMag, nUnit.Y / nMag, nUnit.Z / nMag)", block)
        self.assertLess(block.index("local nScale ="), block.index("craterAt = craterAt % CRATER.slots + 1"))

        def crater_normal(normal):
            pos = (0.0, 0.0, 0.0)
            if any(not isinstance(v, (int, float)) or v != v or abs(v) == math.inf for v in normal):
                return None
            if normal[1] < math.cos(math.radians(60)):
                return None
            scale = max(abs(normal[0]), abs(normal[1]), abs(normal[2]))
            if scale < 1e-6:
                return None
            unit = (normal[0] / scale, normal[1] / scale, normal[2] / scale)
            mag = math.sqrt(sum(v * v for v in unit))
            if mag != mag or mag < 1e-6 or abs(mag) == math.inf:
                return None
            n = tuple(v / mag for v in unit)
            point = tuple(pos[i] + n[i] * 0.05 for i in range(3))
            if any(v != v or abs(v) == math.inf for v in point):
                return None
            return n

        self.assertEqual((0.0, 1.0, 0.0), crater_normal((0.0, 1e308, 0.0)))
        self.assertEqual((0.0, 1.0, 0.0), crater_normal((0.0, 1.0, 0.0)))
        self.assertIsNone(crater_normal((0.0, float("nan"), 0.0)))
        self.assertIsNone(crater_normal((0.0, -1.0, 0.0)))
        self.same_map_copy("client/FootDust.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 10 (Parkour climb normal)
    def test_round10_parkour_climb_normal_scaled_finite(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        block = self.section(p, "if state.ended == nil and CFG.climb.on and input.forward == true", "local climbing = state.mode")
        self.assertIn("local wScale = math.max(math.abs(nx), math.abs(ny), math.abs(nz))", block)
        self.assertIn("if wScale > 1e-6 then nx, ny, nz = nx / wScale, ny / wScale, nz / wScale else nx, ny, nz = 0, 0, 0 end", block)
        self.assertIn("state.climbNormal = { x = nx, y = ny, z = nz }", block)

        def climb_dir(nx, ny, nz):
            scale = max(abs(nx), abs(ny), abs(nz))
            if scale > 1e-6:
                nx, ny, nz = nx / scale, ny / scale, nz / scale
            else:
                nx = ny = nz = 0.0
            flat = math.sqrt(nx * nx + nz * nz)
            if flat > 1e-6:
                return (-nx / flat, -nz / flat), (nx, ny, nz)
            return None, (nx, ny, nz)

        direction, normal = climb_dir(1e200, 0.0, 0.0)
        self.assertEqual((-1.0, 0.0), tuple(round(v, 9) for v in direction))
        self.assertTrue(all(abs(v) <= 1 and v == v for v in normal))
        direction, _ = climb_dir(0.0, 0.0, -1.0)
        self.assertEqual((0.0, 1.0), tuple(round(v, 9) for v in direction))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 11 (Parkour strict booleans)
    def test_round11_parkour_truthy_nonboolean_inputs_rejected(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        self.assertIn("if not C.on or input.jump == true or input.forward ~= true then", p)
        self.assertIn("elseif input.jump == true then", p)
        self.assertIn("and input.dash == true", p)
        self.assertIn("and input.dive == true and state.cooldown.roll <= 0", p)

        def climb_ends(on, jump, forward) -> bool:
            return (not on) or jump is True or forward is not True

        def dash_starts(mode, dash, uses=1, cooldown=0.0) -> bool:
            return mode in ("ground", "air") and dash is True and uses > 0 and cooldown <= 0

        def roll_starts(mode, grounded, dive, cooldown=0.0) -> bool:
            return mode == "ground" and grounded and dive is True and cooldown <= 0

        def wallrun_jumps(jump) -> bool:
            return jump is True

        self.assertFalse(climb_ends(True, "false", True))
        self.assertTrue(climb_ends(True, True, True))
        self.assertFalse(dash_starts("ground", "false"))
        self.assertTrue(dash_starts("ground", True))
        self.assertFalse(roll_starts("ground", True, "x"))
        self.assertTrue(roll_starts("ground", True, True))
        self.assertFalse(wallrun_jumps("false"))
        self.assertTrue(wallrun_jumps(True))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 12 (PlayerMoves climb state)
    def test_round12_playermoves_climb_state_finite(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        self.assertIn("dir = { x = safeNumber(climbDir and climbDir.x, 0), z = safeNumber(climbDir and climbDir.z, -1) }", m)
        self.assertIn("top = safeNumber((if wallProbe then wallProbe.top else plan.climbTop), 0)", m)
        self.assertIn("local climbTop = safeNumber(parkourClimb.top, 0)", m)
        self.assertIn("local climbed = safeNumber(parkourClimb.climbed, 0)", m)
        self.assertIn("local dirX = safeNumber(dir and dir.x, 0); local dirZ = safeNumber(dir and dir.z, -1)", m)
        self.assertIn("local df = safeNumber(plan.climbForward, 0) * moveDt", m)

        def safe_number(value, fallback):
            n = value if isinstance(value, (int, float)) else fallback
            if n != n or abs(n) == math.inf:
                return fallback
            return float(n)

        def climb_step(top, climbed, lift, move_dt, dir_x, dir_z, forward):
            climb_top = safe_number(top, 0.0)
            done = safe_number(climbed, 0.0)
            remain = max(0.0, climb_top - done)
            dy = min(safe_number(lift, 0.0) * move_dt, remain)
            done += dy
            dx = safe_number(dir_x, 0.0)
            dz = safe_number(dir_z, -1.0)
            df = safe_number(forward, 0.0) * move_dt
            pos = (dx * df, dy, dz * df)
            return done, pos

        done, pos = climb_step(math.inf, float("nan"), 2.0, 0.1, math.nan, 1e308, math.inf)
        self.assertEqual(0.0, done)
        self.assertTrue(all(v == v and abs(v) != math.inf for v in pos))
        done, pos = climb_step(3.0, 0.0, 2.0, 0.1, 0.0, -1.0, 0.0)
        self.assertAlmostEqual(0.2, done, places=9)
        self.assertEqual((0.0, 0.2, 0.0), tuple(round(v, 9) for v in pos))
        self.same_map_copy("client/PlayerMoves.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 13 (PlayerMoves wall probe dir)
    def test_round13_playermoves_wall_probe_direction_scaled(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        block = self.section(m, "local wallProbe = nil", "local moveInput = if currentlyVaulting")
        self.assertIn("local moveDir = hum.MoveDirection", block)
        self.assertIn("local dirScale = math.max(math.abs(dirX), math.abs(dirZ))", block)
        self.assertIn("if dirScale > 0 then dirX, dirZ = dirX / dirScale, dirZ / dirScale end", block)
        self.assertIn("local lookScale = math.max(math.abs(dirX), math.abs(dirZ))", block)
        self.assertIn("dirX, dirZ = 0, 0\n\t\t\twallProbeCache = nil", block)

        def probe_dir(mx, mz, lx, lz):
            def ok(v):
                return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
            if not ok(mx) or not ok(mz):
                mx, mz = 0.0, 0.0
            scale = max(abs(mx), abs(mz))
            if scale > 0:
                mx, mz = mx / scale, mz / scale
            flat = math.sqrt(mx * mx + mz * mz)
            if flat <= 0.1:
                if not ok(lx) or not ok(lz):
                    lx, lz = 0.0, 0.0
                lscale = max(abs(lx), abs(lz))
                if lscale > 0:
                    lx, lz = lx / lscale, lz / lscale
                flat = math.sqrt(lx * lx + lz * lz)
                if flat > 0.01:
                    return lx / flat, lz / flat, False
                return 0.0, 0.0, True
            if flat > 0.01:
                return mx / flat, mz / flat, False
            return 0.0, 0.0, True

        dx, dz, cleared = probe_dir(1e200, 0.0, 0.0, -1.0)
        self.assertEqual((1.0, 0.0), (round(dx, 9), round(dz, 9)))
        self.assertFalse(cleared)
        dx, dz, cleared = probe_dir(float("nan"), -1.0, 0.0, -1.0)
        self.assertEqual((0.0, -1.0), (round(dx, 9), round(dz, 9)))
        self.assertFalse(cleared)
        dx, dz, cleared = probe_dir(float("nan"), 0.0, math.inf, 0.0)
        self.assertEqual((0.0, 0.0), (dx, dz))
        self.assertTrue(cleared)
        self.same_map_copy("client/PlayerMoves.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 14 (PlayerMoves climb probe hits)
    def test_round14_playermoves_climb_probe_hit_finite(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        climb = self.section(m, "local function probeClimbWall", "local function writeParkour")
        self.assertIn("local moveScale = math.max(math.abs(mx), math.abs(mz)); if moveScale > 0 then flat = Vector3.new(mx / moveScale, 0, mz / moveScale) end", climb)
        self.assertIn("local lookScale = math.max(math.abs(look.X), math.abs(look.Z)); if lookScale > 0 then flat = Vector3.new(look.X / lookScale, 0, look.Z / lookScale) end", climb)
        self.assertIn("if hp.X ~= hp.X or hp.Y ~= hp.Y or hp.Z ~= hp.Z or math.abs(hp.X) == math.huge or math.abs(hp.Y) == math.huge or math.abs(hp.Z) == math.huge or hn.X ~= hn.X or hn.Y ~= hn.Y or hn.Z ~= hn.Z or math.abs(hn.X) == math.huge or math.abs(hn.Y) == math.huge or math.abs(hn.Z) == math.huge then return nil end", climb)
        self.assertIn("if distance ~= distance or math.abs(distance) == math.huge or distance > reach then", climb)
        self.assertIn("if topY ~= topY or math.abs(topY) == math.huge then return nil end", climb)
        self.assertIn("if feetY ~= feetY or math.abs(feetY) == math.huge then feetY = root.Position.Y - 3.0 end", climb)
        self.assertIn("local top = topY - feetY; if top ~= top or math.abs(top) == math.huge then return nil end", climb)
        # Pass 17 anchors stay in the source.
        for needle in (
            "local mx = move.X; local mz = move.Z; if mx ~= mx or mz ~= mz or math.abs(mx) == math.huge or math.abs(mz) == math.huge then mx, mz = 0, 0 end; local flat = Vector3.new(mx, 0, mz)",
            "if look.X ~= look.X or look.Z ~= look.Z or math.abs(look.X) == math.huge or math.abs(look.Z) == math.huge then return nil end",
            "if flat.Magnitude ~= flat.Magnitude or flat.Magnitude < 0.01 then",
        ):
            self.assertIn(needle, climb)

        def climb_probe(mx, mz, lx, lz, hit_pos, hit_normal, top_y, feet_y):
            def ok(v):
                return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
            if not ok(mx) or not ok(mz):
                mx, mz = 0.0, 0.0
            scale = max(abs(mx), abs(mz))
            if scale > 0:
                mx, mz = mx / scale, mz / scale
            flat = math.sqrt(mx * mx + mz * mz)
            if flat > 0.1:
                direction = (mx / flat, mz / flat)
            else:
                if not ok(lx) or not ok(lz):
                    return None
                lscale = max(abs(lx), abs(lz))
                if lscale > 0:
                    lx, lz = lx / lscale, lz / lscale
                flat = math.sqrt(lx * lx + lz * lz)
                if not ok(flat) or flat < 0.01:
                    return None
                direction = (lx / flat, lz / flat)
            if any(not ok(v) for v in (*hit_pos, *hit_normal)):
                return None
            dot = direction[0] * hit_normal[0] + direction[1] * hit_normal[2]
            if dot > -0.05:
                return None
            distance = math.hypot(hit_pos[0], hit_pos[2])
            if not ok(distance) or distance > 3.0:
                return None
            if not ok(top_y):
                return None
            if not ok(feet_y):
                feet_y = -3.0
            top = top_y - feet_y
            if not ok(top):
                return None
            return direction, top

        self.assertEqual(((1.0, 0.0), 3.0), climb_probe(1e200, 0.0, 0.0, -1.0, (-1.0, 1.0, 0.0), (-1.0, 0.0, 0.0), 3.0, 0.0))
        self.assertIsNone(climb_probe(0.0, -1.0, 0.0, -1.0, (float("nan"), 1.0, 0.0), (-1.0, 0.0, 0.0), 3.0, 0.0))
        self.assertIsNone(climb_probe(0.0, -1.0, 0.0, -1.0, (-1.0, 1.0, 0.0), (float("nan"), 0.0, 0.0), 3.0, 0.0))
        self.assertEqual(((0.0, -1.0), 6.0), climb_probe(0.0, -1.0, 0.0, -1.0, (0.0, 1.0, -1.0), (0.0, 0.0, 1.0), 3.0, math.nan))
        self.same_map_copy("client/PlayerMoves.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 15 (PlayerMoves vault baseY)
    def test_round15_playermoves_vault_base_y_sanitized(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        self.assertIn("baseY = safeNumber(root.Position.Y, 0),", m)
        self.assertNotIn("baseY = root.Position.Y,", m)
        self.assertIn("local landingBaseY = safeNumber(parkourVault.baseY, safeNumber(root.Position.Y, 0))", m)
        self.assertIn("Vector3.new(0, landingBaseY - root.Position.Y, 0)", m)
        self.assertNotIn("Vector3.new(0, parkourVault.baseY - root.Position.Y, 0)", m)
        # Pass 19 per-frame vault sanitizing stays in place.
        for needle in ("local vaultHeight = tonumber(parkourVault.height) or Parkour.CFG.vault.rise",
                       "local vaultSpeed = tonumber(parkourVault.speed) or Parkour.CFG.vault.speed",
                       "local vaultDirX = tonumber(parkourVault.dir.x) or 0",
                       "local vaultDirZ = tonumber(parkourVault.dir.z) or -1",
                       "local vaultBaseY = tonumber(parkourVault.baseY) or root.Position.Y"):
            self.assertIn(needle, m)

        def safe_number(value, fallback):
            n = value if isinstance(value, (int, float)) else fallback
            if n != n or abs(n) == math.inf:
                return float(fallback)
            return float(n)

        def landing_y(stored, root_y):
            base = safe_number(stored, safe_number(root_y, 0.0))
            return base - root_y

        self.assertEqual(0.0, landing_y(math.inf, 3.0))
        self.assertEqual(0.0, landing_y(float("nan"), 3.0))
        self.assertAlmostEqual(-2.0, landing_y(1.0, 3.0), places=9)
        self.same_map_copy("client/PlayerMoves.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 16 (MoveFeel roll Dead state)
    def test_round16_movefeel_roll_resets_on_dead_state(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        roll = self.section(f, "local function rollFrame(dt)", "RunService:BindToRenderStep")
        self.assertIn("if humanoid:GetState() == Enum.HumanoidStateType.Dead then", roll)
        self.assertLess(roll.index("Enum.HumanoidStateType.Dead"), roll.index("local turnBank ="))
        self.assertLess(roll.index("Enum.HumanoidStateType.Dead"), roll.index("camera.CFrame = camera.CFrame"))
        self.assertIn("clear(character)", roll)

        def roll_active(health, sit, stand, state) -> bool:
            if not isinstance(health, (int, float)) or health != health or abs(health) == math.inf or health <= 0 or sit or stand:
                return False
            if state == "Dead":
                return False
            return True

        self.assertFalse(roll_active(100, False, False, "Dead"))
        self.assertFalse(roll_active(100, True, False, "Running"))
        self.assertFalse(roll_active(100, False, True, "Running"))
        self.assertTrue(roll_active(100, False, False, "Running"))
        self.same_map_copy("client/MoveFeel.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 17 (MoveFeel arms Dead state)
    def test_round17_movefeel_arms_reset_on_dead_state(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        arms = self.section(f, "local function armFrame(dt)", "local function rollFrame")
        self.assertIn("if humanoid:GetState() == Enum.HumanoidStateType.Dead then", arms)
        self.assertLess(arms.index("Enum.HumanoidStateType.Dead"), arms.index("if armState.character ~= character then"))
        self.assertIn("forgetCharacter()", arms)

        def arms_allowed(health, sit, stand, state) -> bool:
            if not isinstance(health, (int, float)) or health != health or abs(health) == math.inf or health <= 0 or sit or stand:
                return False
            if state == "Dead":
                return False
            return True

        self.assertFalse(arms_allowed(100, False, False, "Dead"))
        self.assertTrue(arms_allowed(100, False, False, "Running"))
        self.same_map_copy("client/MoveFeel.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 18 (Stance Dead reset)
    def test_round18_stance_pose_resets_on_dead_state(self) -> None:
        s = code(SRC / "client" / "StancePoseRunner.luau")
        frame = self.section(s, "local function frame(_dt)", "player.CharacterRemoving:Connect")
        self.assertIn("if humanoid:GetState() == Enum.HumanoidStateType.Dead then", frame)
        self.assertLess(frame.index("Enum.HumanoidStateType.Dead"), frame.index("local key = readStance(character)"))
        dead_block = frame[frame.index("if humanoid:GetState() == Enum.HumanoidStateType.Dead then"):frame.index("local key = readStance(character)")]
        self.assertIn("restorePose(state)", dead_block)
        self.assertIn('publish(state, "stand")', dead_block)

        def stance_frame(active, key, health, sit, stand, state):
            if not isinstance(health, (int, float)) or health != health or health <= 0 or sit or stand or state == "Dead":
                return (False, "stand")
            if key == "stand":
                return (False, "stand")
            return (True, key)

        self.assertEqual((False, "stand"), stance_frame(True, "crouch", 100, False, False, "Dead"))
        self.assertEqual((True, "crouch"), stance_frame(True, "crouch", 100, False, False, "Running"))
        self.assertEqual((False, "stand"), stance_frame(True, "crouch", 100, True, False, "Seated"))
        self.same_map_copy("client/StancePoseRunner.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 19 (FootIK weightNow)
    def test_round19_footik_planted_weight_nonnumber_guarded(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        step = self.section(f, "function FootIK.step(state, leg, dt: number): boolean", "function FootIK.start(character)")
        self.assertIn('local weightNow = tonumber(state[leg.name .. "Weight"]) or 0; if weightNow ~= weightNow or math.abs(weightNow) == math.huge then weightNow = 0 end', step)
        self.assertLess(step.index("local weightNow ="), step.index("FootIK.planted(weightNow"))

        def planted(weight, reason, airborne) -> bool:
            if not isinstance(weight, (int, float)) or weight != weight or abs(weight) == math.inf:
                weight = 0.0
            return weight > 0 and reason == "flat" and not airborne

        self.assertFalse(planted("bad", "flat", False))
        self.assertFalse(planted(float("nan"), "flat", False))
        self.assertTrue(planted(0.5, "flat", False))
        self.assertFalse(planted(0.5, "flat", True))
        self.same_map_copy("client/FootIK.luau")
        self.baseline_ok()

    # ------------------------------------------------------------------ round 20 (FootIK target orientation)
    def test_round20_footik_target_frame_nonfinite_orientation_fallback(self) -> None:
        f = code(SRC / "client" / "FootIK.luau")
        self.assertIn("local function finiteFootCFrame(cf)", f)
        step = self.section(f, "function FootIK.step(state, leg, dt: number): boolean", "function FootIK.start(character)")
        self.assertIn("local footCFrame = foot.CFrame; local footFrameOk = finiteFootCFrame(footCFrame)", step)
        self.assertIn("target.CFrame = if footFrameOk then CFrame.new(place) * (footCFrame - footCFrame.Position) else CFrame.new(place)", step)
        self.assertIn("target.CFrame = if footFrameOk then footCFrame else CFrame.new(foot.Position)", step)
        self.assertLess(step.index("local footCFrame ="), step.index("target.CFrame ="))

        def finite_cframe(pos, xv, yv, zv) -> bool:
            vals = (*pos, *xv, *yv, *zv)
            return all(isinstance(v, (int, float)) and v == v and abs(v) != math.inf for v in vals)

        def target_frame(pos, xv, yv, zv, place):
            if finite_cframe(pos, xv, yv, zv):
                return ("oriented", place)
            return ("fallback", place)

        good = ((0, 1, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
        bad = ((0, 1, 0), (float("nan"), 0, 0), (0, 1, 0), (0, 0, 1))
        self.assertEqual(("oriented", (1, 2, 3)), target_frame(*good, (1, 2, 3)))
        self.assertEqual(("fallback", (1, 2, 3)), target_frame(*bad, (1, 2, 3)))
        self.same_map_copy("client/FootIK.luau")
        self.baseline_ok()


if __name__ == "__main__":
    unittest.main()
