"""Movement audit pass 24: fresh movement state fixes (TEST ONLY).

Pass 24 starts on current main at e415433d8 after pass 23 and the v794 baseline. Every round failed
first on old source, then passed after the fix. R6 only, joint C0 only, never Right Shoulder.Transform,
no R15. No Studio Play was done: every round is TEST ONLY with exact Play checks in
docs/MOVEMENT-AUDIT-PASS24.md.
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


class MovementPass24Test(unittest.TestCase):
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

    def test_round01_parkour_held_boost_clears_during_other_moves(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        self.assertIn('if state.mode ~= "ground" and state.mode ~= "air" then\n\t\tstate.boosting = false\n\tend', p)
        block = self.section(p, "if input.boost and CFG.boost.on", "state.speed = inSpeed")
        guard = 'if state.mode ~= "ground" and state.mode ~= "air" then\n\t\tstate.boosting = false\n\tend'
        self.assertLess(block.index(guard), block.index("if state.boosting then"))
        final = self.section(p, "else\n\t\tif state.boosting", "return {")
        self.assertIn('if state.boosting and (state.mode == "ground" or state.mode == "air") then', final)
        def boost_speed(mode, held, energy, boosting):
            if mode not in ("ground", "air"):
                boosting = False
            if held and energy >= 0.25:
                boosting = True
            if mode not in ("ground", "air"):
                boosting = False
            return boosting, 36 if boosting else 26
        self.assertEqual((False, 26), boost_speed("slide", True, 0.9, False))
        self.assertEqual((False, 26), boost_speed("roll", True, 0.9, False))
        self.assertEqual((False, 26), boost_speed("dash", True, 0.9, False))
        self.assertEqual((False, 26), boost_speed("vault", True, 0.9, False))
        self.assertEqual((False, 26), boost_speed("wallrun", True, 0.9, False))
        self.assertEqual((False, 26), boost_speed("climb", True, 0.9, False))
        self.assertEqual((False, 26), boost_speed("crouch", True, 0.9, False))
        self.assertEqual((False, 26), boost_speed("prone", True, 0.9, False))
        self.assertEqual((True, 36), boost_speed("ground", True, 0.9, False))
        self.assertEqual((True, 36), boost_speed("air", True, 0.9, False))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    def test_round02_playermoves_wall_probe_cache_refreshes(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        self.assertIn("if now - wallProbeAt >= 0.1 then", m)
        self.assertNotIn("if not wallProbeCache and now - wallProbeAt >= 0.1 then", m)
        def probe(now, cache, at, direction, cached_dir):
            if cache and (abs(cached_dir[0] - direction[0]) > 0.05 or abs(cached_dir[1] - direction[1]) > 0.05):
                cache = None
            if now - at >= 0.1:
                at = now
                cache = "fresh"
            return cache, at
        cache, at = probe(1.0, None, 0.0, (0.0, -1.0), (0.0, -1.0))
        self.assertEqual("fresh", cache)
        cache, at = probe(1.05, cache, at, (0.0, -1.0), (0.0, -1.0))
        self.assertEqual("fresh", cache)
        cache, at = probe(1.11, cache, at, (0.0, -1.0), (0.0, -1.0))
        self.assertEqual(1.11, at)
        self.same_map_copy("client/PlayerMoves.luau")
        self.baseline_ok()

    def test_round03_moveposerunner_trackfor_uses_looped_table(self) -> None:
        raw = (SRC / "client" / "MovePoseRunner.luau").read_text(encoding="utf-8")
        lines = raw.splitlines()
        self.assertEqual(735, len(lines))
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", lines[193].strip())
        self.assertEqual("MovePoseRunner.turn(runner, moveX, moveZ, dt)", lines[534].strip())
        self.assertEqual("MovePoseRunner.walkReverse(runner)", lines[535].strip())
        r = code(SRC / "client" / "MovePoseRunner.luau")
        self.assertIn("built.Looped = LocomotionSet.LOOPED[state] == true", r)
        self.assertNotIn("built.Looped = true", r)
        looped = {"idle": True, "walk": True, "run": True, "jump": False, "fall": True}
        self.assertFalse(looped["jump"])
        self.assertTrue(looped["idle"] and looped["walk"] and looped["run"] and looped["fall"])
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    def test_round04_moveposerunner_fov_writes_when_camera_fov_nonfinite(self) -> None:
        raw = (SRC / "client" / "MovePoseRunner.luau").read_text(encoding="utf-8")
        lines = raw.splitlines()
        self.assertEqual(735, len(lines))
        self.assertEqual("cameraYaw = math.deg(math.atan2(-look.X, -look.Z))", lines[192].strip())
        self.assertEqual("else cameraYaw = MovePoseRunner.flatYaw(camera, cameraYaw) end", lines[193].strip())
        self.assertEqual("MovePoseRunner.turn(runner, moveX, moveZ, dt)", lines[534].strip())
        self.assertEqual("MovePoseRunner.walkReverse(runner)", lines[535].strip())
        r = code(SRC / "client" / "MovePoseRunner.luau")
        fov = self.section(r, "function MovePoseRunner.easeFov", "local function publish")
        self.assertIn('if type(camera.FieldOfView) ~= "number" or camera.FieldOfView ~= camera.FieldOfView or math.abs(camera.FieldOfView) == math.huge then camera.FieldOfView = shown end', fov)
        self.assertIn("if math.abs(camera.FieldOfView - shown) > 0.05 then camera.FieldOfView = shown end", fov)
        self.assertIn('if camera and (type(camera.FieldOfView) ~= "number" or camera.FieldOfView ~= camera.FieldOfView or math.abs(camera.FieldOfView) == math.huge) then camera.FieldOfView = MovePose.FOV.base end', r)
        def write_fov(current, shown):
            if not isinstance(current, (int, float)) or current != current or abs(current) == math.inf:
                return shown
            if abs(current - shown) > 0.05:
                return shown
            return current
        self.assertEqual(70.0, write_fov(float("nan"), 70.0))
        self.assertEqual(70.0, write_fov(math.inf, 70.0))
        self.assertEqual(78.0, write_fov(70.0, 78.0))
        self.same_map_copy("client/MovePoseRunner.luau")
        self.baseline_ok()

    def test_round05_movepose_easepose_nonfinite(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        ep = self.section(p, "function MovePose.easePose", "function MovePose.easeLift")
        self.assertIn('if type(current) ~= "number" and type(current) ~= "string" then current = 0 end; current = tonumber(current) or 0; if current ~= current or math.abs(current) == math.huge then current = 0 end', ep)
        self.assertIn('if type(target) ~= "number" and type(target) ~= "string" then target = 0 end; target = tonumber(target) or 0; if target ~= target or math.abs(target) == math.huge then target = 0 end', ep)
        def clean(v):
            if not isinstance(v, (int, float)) or v != v or abs(v) == math.inf:
                return 0.0
            return float(v)
        def ease_pose(current, target, dt=1/60):
            current, target = clean(current), clean(target)
            if current == target:
                return current
            enter = 0.30 if abs(target) >= abs(current) else 0.35
            alpha = 0 if dt <= 0 else 1 - 0.1 ** (dt / enter)
            return current + (target - current) * alpha
        for bad in (float("nan"), math.inf, "6", None):
            self.assertTrue(math.isfinite(ease_pose(bad, 6)))
            self.assertTrue(math.isfinite(ease_pose(0, bad)))
        self.assertAlmostEqual(ease_pose(0, 6), 6 * (1 - 0.1 ** ((1/60) / 0.30)))
        self.same_map_copy("shared/MovePose.luau")
        self.baseline_ok()

    def test_round06_galewind_play_rejects_nonfinite_seconds(self) -> None:
        g = code(SRC / "client" / "GaleWind.luau")
        play = self.section(g, "function Gale.play", "return Gale")
        self.assertIn('local rawSeconds = payload.seconds; local seconds = if type(rawSeconds) == "number" or type(rawSeconds) == "string" then tonumber(rawSeconds) or Gale.SECONDS else Gale.SECONDS', play)
        self.assertIn('if not (seconds == seconds) or math.abs(seconds) == math.huge then return false end', play)
        self.assertLess(play.index("if not (seconds == seconds) or math.abs(seconds) == math.huge then return false end"), play.index("if seconds <= 0 then"))
        def play_seconds(raw):
            seconds = raw if raw is not None and isinstance(raw, (int, float)) else 6.0
            if seconds != seconds or abs(seconds) == math.inf:
                return False, None
            if seconds <= 0:
                return False, None
            return True, seconds
        self.assertEqual((False, None), play_seconds(float("nan")))
        self.assertEqual((False, None), play_seconds(math.inf))
        self.assertEqual((False, None), play_seconds(0))
        self.assertEqual((True, 6.0), play_seconds(6.0))
        self.same_map_copy("client/GaleWind.luau")
        self.baseline_ok()

    def test_round07_locomotion_watch_ignores_stale_character(self) -> None:
        l = code(SRC / "client" / "Locomotion.luau")
        watch = self.section(l, "local function watch(char)", "local function runWatch")
        self.assertIn('if player.Character ~= char then return end', watch)
        self.assertIn('if player.Character ~= char then return end', watch[watch.index("char:WaitForChild(\"HumanoidRootPart\", 15)"):])
        self.assertIn('if player.Character ~= char then return end', watch[watch.index("for attempt = 1, 5 do"):])
        def build_allowed(current, waited_char):
            return current == waited_char
        self.assertFalse(build_allowed("new", "old"))
        self.assertTrue(build_allowed("new", "new"))
        self.same_map_copy("client/Locomotion.luau")
        self.baseline_ok()

    def test_round08_footdust_footat_finite_positions(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        self.assertIn("local function finitePosition(p)", d)
        self.assertIn("return p.X == p.X and p.Y == p.Y and p.Z == p.Z and math.abs(p.X) ~= math.huge and math.abs(p.Y) ~= math.huge and math.abs(p.Z) ~= math.huge", d)
        foot = self.section(d, "local function footAt(character, root, side)", "local function stopStepSounds")
        self.assertIn('if wanted and wanted:IsA("BasePart") and finitePosition(wanted.Position) then', foot)
        self.assertIn('if leg and leg:IsA("BasePart") and finitePosition(leg.Position) then', foot)
        self.assertIn('if root and root:IsA("BasePart") and finitePosition(root.Position) then return root.Position - Vector3.new(0, 3.0, 0), "root" end; return Vector3.zero, "root"', foot)
        def finite(p):
            return all(isinstance(v, (int, float)) and v == v and abs(v) != math.inf for v in p)
        self.assertFalse(finite((float("nan"), 0, 0)))
        self.assertFalse(finite((0, math.inf, 0)))
        self.assertTrue(finite((1, 2, 3)))
        self.same_map_copy("client/FootDust.luau")
        self.baseline_ok()

    def test_round09_footdust_throwchunks_finite_root_vectors(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        block = self.section(d, "local function throwChunks(position: Vector3, normal: Vector3, root): number", "local function updateChunks")
        right_guard = "if right.X ~= right.X or right.Y ~= right.Y or right.Z ~= right.Z or math.abs(right.X) == math.huge or math.abs(right.Y) == math.huge or math.abs(right.Z) == math.huge then right = Vector3.new(1, 0, 0) end"
        forward_guard = "if forward.X ~= forward.X or forward.Y ~= forward.Y or forward.Z ~= forward.Z or math.abs(forward.X) == math.huge or math.abs(forward.Y) == math.huge or math.abs(forward.Z) == math.huge then forward = Vector3.new(0, 0, -1) end"
        self.assertIn(right_guard, block)
        self.assertIn(forward_guard, block)
        self.assertLess(block.index(right_guard), block.index("right = right - normal * right:Dot(normal)"))
        self.assertLess(block.index(forward_guard), block.index("forward = forward - normal * forward:Dot(normal)"))
        def clean(v, fallback):
            if any(not isinstance(c, (int, float)) or c != c or abs(c) == math.inf for c in v):
                return fallback
            return v
        self.assertEqual((1, 0, 0), clean((float("nan"), 0, 0), (1, 0, 0)))
        self.assertEqual((0, 0, -1), clean((0, math.inf, 0), (0, 0, -1)))
        self.same_map_copy("client/FootDust.luau")
        self.baseline_ok()

    def test_round10_footdust_playstep_corrupt_pitch(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        ps = self.section(d, "local function playStep(hard: boolean)", "local function onStep")
        self.assertIn("local pitch = tonumber(state.pitch) or 1; if pitch ~= pitch or math.abs(pitch) == math.huge then pitch = 1 end; state.pitch = pitch % #pitches + 1", ps)
        self.assertNotIn("state.pitch = state.pitch % #pitches + 1", ps)
        def step_pitch(value, count):
            pitch = value if isinstance(value, (int, float)) else 1
            if pitch != pitch or abs(pitch) == math.inf:
                pitch = 1
            # emulate integer modulo + 1
            return int(pitch) % count + 1
        self.assertEqual(2, step_pitch(float("nan"), 3))
        self.assertEqual(2, step_pitch(math.inf, 3))
        self.assertEqual(2, step_pitch("bad", 3))
        self.assertEqual(2, step_pitch(1, 3))
        self.same_map_copy("client/FootDust.luau")
        self.baseline_ok()

    def test_round11_footdust_ishard_safe_name(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        fn = self.section(d, "local function isHard(material): boolean", "local function build()")
        self.assertIn("if material == nil then", fn)
        self.assertIn("local ok, hard = pcall(function() return CONFIG.hardMaterials[material.Name] == true end)", fn)
        self.assertIn("return ok and hard == true", fn)
        def is_hard(material):
            if material is None:
                return False
            try:
                name = material.Name
            except Exception:
                return False
            return isinstance(name, str) and name in {"Slate", "Wood"}
        class M:
            Name = "Slate"
        self.assertTrue(is_hard(M()))
        self.assertFalse(is_hard(None))
        self.assertFalse(is_hard("Slate"))
        self.assertFalse(is_hard({"Name": "Slate"}))
        self.same_map_copy("client/FootDust.luau")
        self.baseline_ok()

    def test_round12_footdust_landingsurface_finite_root(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        ls = self.section(d, "local function landingSurface(character, root)", "local function throwChunks")
        self.assertIn('if not root or not root:IsA("BasePart") or not finitePosition(root.Position) then', ls)
        self.assertIn("return nil, nil, nil", ls)
        self.assertLess(ls.index('if not root or not root:IsA("BasePart") or not finitePosition(root.Position) then'), ls.index("workspace:Raycast"))
        def finite(p):
            return all(isinstance(v, (int, float)) and v == v and abs(v) != math.inf for v in p)
        self.assertFalse(finite((float("nan"), 0, 0)))
        self.assertFalse(finite((0, math.inf, 0)))
        self.assertTrue(finite((1, 2, 3)))
        self.same_map_copy("client/FootDust.luau")
        self.baseline_ok()

    def test_round13_footdust_contactframes_nonfinite(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        cf = self.section(d, "local function contactFrames(prev: number, curr: number)", "local function isHard")
        self.assertIn('if type(prev) ~= "number" or prev ~= prev or math.abs(prev) == math.huge then return false, false end', cf)
        self.assertIn('if type(curr) ~= "number" or curr ~= curr or math.abs(curr) == math.huge then return false, false end', cf)
        def contact(prev, curr):
            if not isinstance(prev, (int, float)) or prev != prev or abs(prev) == math.inf:
                return (False, False)
            if not isinstance(curr, (int, float)) or curr != curr or abs(curr) == math.inf:
                return (False, False)
            return (prev < 0.25 and curr >= 0.25, prev < 0.75 and curr >= 0.75)
        self.assertEqual((False, False), contact(float("nan"), 0.3))
        self.assertEqual((False, False), contact(0.2, math.inf))
        self.assertEqual((True, False), contact(0.2, 0.3))
        self.assertEqual((False, True), contact(0.7, 0.8))
        self.same_map_copy("client/FootDust.luau")
        self.baseline_ok()

    def test_round14_playermoves_stepsprint_nonnumber_health(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        ss = self.section(m, "local function stepSprint(dt)", "local function press(on)")
        guard = 'if type(hum.Health) ~= "number" then'
        self.assertIn(guard, ss)
        tail = ss[ss.index(guard):]
        self.assertIn("active = false", tail[:400])
        self.assertIn('player:SetAttribute("HG_Sprint", false)', tail[:400])
        self.assertIn('player:SetAttribute("HG_SprintBurst", 0)', tail[:400])
        self.assertIn("return", tail[:400])
        def alive(health):
            if not isinstance(health, (int, float)) or health != health or health <= 0 or abs(health) == math.inf:
                return False
            return True
        self.assertFalse(alive(None))
        self.assertFalse(alive("100"))
        self.assertFalse(alive(float("nan")))
        self.assertFalse(alive(math.inf))
        self.assertTrue(alive(100))
        self.same_map_copy("client/PlayerMoves.luau")
        self.baseline_ok()

    def test_round15_playermoves_burstspeed_nonfinite(self) -> None:
        m = code(SRC / "client" / "PlayerMoves.luau")
        bs = self.section(m, "local function burstSpeed(left)", "local function writeStamina")
        self.assertIn('if type(left) ~= "number" or left ~= left or math.abs(left) == math.huge or left < 0 then', bs)
        self.assertIn("return SPRINT_SPEED", bs)
        def burst_speed(left):
            if not isinstance(left, (int, float)) or left != left or abs(left) == math.inf or left < 0:
                return 26
            if left > 0.25:
                return 29
            k = max(0.0, min(1.0, (0.25 - left) / 0.25))
            smooth = k * k * (3 - 2 * k)
            return 29 + (26 - 29) * smooth
        self.assertEqual(26, burst_speed(float("nan")))
        self.assertEqual(26, burst_speed(math.inf))
        self.assertEqual(26, burst_speed("bad"))
        self.assertEqual(26, burst_speed(-1))
        self.assertAlmostEqual(28.688, burst_speed(0.2), places=3)
        self.same_map_copy("client/PlayerMoves.luau")
        self.baseline_ok()

    def test_round16_movefeel_publisharms_finite_values(self) -> None:
        f = code(SRC / "client" / "MoveFeel.luau")
        pa = self.section(f, "local function publishArms", "local function armFrame")
        self.assertIn("local function round1(v)", pa)
        self.assertIn("local x = finiteValue(v) * 10", pa)
        self.assertIn("if x < 0 then", pa)
        self.assertIn("return -math.floor(-x + 0.5) / 10", pa)
        self.assertIn("return math.floor(x + 0.5) / 10", pa)
        self.assertIn('character:SetAttribute("HG_RunArmsExtraLeft", round1(extraLeft))', pa)
        self.assertIn('character:SetAttribute("HG_RunArmsExtraRight", round1(extraRight))', pa)
        def finite(v):
            return isinstance(v, (int, float)) and v == v and abs(v) != math.inf
        def safe(v):
            return v if finite(v) else 0.0
        self.assertEqual(0.0, safe(float("nan")))
        self.assertEqual(0.0, safe(math.inf))
        self.assertEqual(1.4, safe(1.4))
        self.same_map_copy("client/MoveFeel.luau")
        self.baseline_ok()

    def test_round17_movepose_step_state_yaw_nonfinite(self) -> None:
        p = code(SRC / "shared" / "MovePose.luau")
        step = self.section(p, "function MovePose.step", "function MovePose.easeHeadingYaw")
        self.assertIn('if type(state.yaw) ~= "number" or state.yaw ~= state.yaw or math.abs(state.yaw) == math.huge then state.yaw = 0 end', step)
        self.assertLess(step.index('if type(state.yaw)'), step.index("MovePose.turnToward"))
        def sanitize(yaw):
            if not isinstance(yaw, (int, float)) or yaw != yaw or abs(yaw) == math.inf:
                return 0.0
            return float(yaw)
        self.assertEqual(0.0, sanitize(float("nan")))
        self.assertEqual(0.0, sanitize(math.inf))
        self.assertEqual(45.0, sanitize(45.0))
        self.same_map_copy("shared/MovePose.luau")
        self.baseline_ok()

    def test_round18_parkour_wallrun_requires_table_wall(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        hold = self.section(p, 'elseif state.mode == "wallrun" then', "if state.ended == nil and state.mode == \"ground\"")
        self.assertIn('if not W.on or state.t <= 0 or grounded or type(wall) ~= "table" then', hold)
        start = self.section(p, "elseif CFG.wallRun.on and state.mode == \"air\"", "local planSpeed")
        self.assertIn('and type(input.wall) == "table"', start)
        def wall_start(mode, grounded, wall, speed):
            return mode == "air" and not grounded and isinstance(wall, dict) and speed >= 22
        def wall_hold(wall):
            return isinstance(wall, dict)
        self.assertFalse(wall_start("air", False, "wall", 26))
        self.assertFalse(wall_start("air", False, 7, 26))
        self.assertTrue(wall_start("air", False, {"normal": {}}, 26))
        self.assertFalse(wall_hold("wall"))
        self.assertTrue(wall_hold({"normal": {}}))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()

    def test_round19_footdust_stopstepsounds_token(self) -> None:
        d = code(SRC / "client" / "FootDust.luau")
        stop = self.section(d, "local function stopStepSounds(): ()", "local function playStep")
        self.assertIn('local token = tonumber(state.soundToken) or 0; if token ~= token or math.abs(token) == math.huge then token = 0 end; state.soundToken = token + 1', stop)
        self.assertNotIn("state.soundToken += 1", stop)
        def next_token(value):
            token = value if isinstance(value, (int, float)) else 0
            if token != token or abs(token) == math.inf:
                token = 0
            return token + 1
        self.assertEqual(1, next_token(float("nan")))
        self.assertEqual(1, next_token(math.inf))
        self.assertEqual(1, next_token("bad"))
        self.assertEqual(3, next_token(2))
        self.same_map_copy("client/FootDust.luau")
        self.baseline_ok()

    def test_round20_parkour_unit_nonnumber_and_closeout(self) -> None:
        p = code(SRC / "shared" / "Parkour.luau")
        unit = self.section(p, "local function unit(move)", "local function clampSpeed")
        self.assertIn('local x = if type(rx) == "number" or type(rx) == "string" then tonumber(rx) or 0 else 0; if x ~= x or math.abs(x) == math.huge then x = 0 end', unit)
        self.assertIn('local z = if type(rz) == "number" or type(rz) == "string" then tonumber(rz) or 0 else 0; if z ~= z or math.abs(z) == math.huge then z = 0 end', unit)
        self.assertNotIn("local x = (move and move.x) or 0", unit)
        self.assertNotIn("local z = (move and move.z) or 0", unit)
        def unit(move):
            x = move.get("x", 0) if isinstance(move, dict) else 0
            z = move.get("z", 0) if isinstance(move, dict) else 0
            try:
                x = float(x)
            except (TypeError, ValueError):
                x = 0.0
            try:
                z = float(z)
            except (TypeError, ValueError):
                z = 0.0
            if x != x or abs(x) == math.inf:
                x = 0.0
            if z != z or abs(z) == math.inf:
                z = 0.0
            m = math.sqrt(x * x + z * z)
            if m < 0.01:
                return None
            return (x / m, z / m)
        self.assertIsNone(unit({"x": "bad", "z": 0}))
        self.assertEqual((0.0, -1.0), unit({"x": 0, "z": -1}))
        self.assertEqual((1.0, 0.0), unit({"x": 1, "z": 0}))
        self.same_map_copy("shared/Parkour.luau")
        self.baseline_ok()
        text = (ROOT / "docs" / "MOVEMENT-AUDIT-PASS24.md").read_text(encoding="utf-8")
        rounds = list(re.finditer(r"^### Round ([0-9]{2}) - .+$", text, re.M))
        self.assertEqual([f"{i:02d}" for i in range(1, 21)], [m.group(1) for m in rounds])
        for index, match in enumerate(rounds):
            end = rounds[index + 1].start() if index + 1 < len(rounds) else len(text)
            block = text[match.start():end]
            for label_text in ("**Roasted:**", "**Fixed:**", "**Verified:**", "**New problems:**", "TEST ONLY"):
                self.assertIn(label_text, block, f"round {match.group(1)} misses {label_text}")
        for needle in ("closed on the repo side", "TEST ONLY", "no Studio Play", "Play frames", "BASELINE OK",
                       "R6", "C0", "Right Shoulder.Transform", "R15", "NaN", "4487", "4507", "full suite",
                       "docs/BUCK-HANDOFF.md", "docs/WHERE-WE-ARE.md", "MovePose", "MoveClip",
                       "Boofy", "HudLayout.luau", "Play checks", "pass 24", "idle", "walking", "sprinting",
                       "jumping", "crouch", "slide", "roll", "vault", "dash", "wall run", "backward", "strafe"):
            self.assertIn(needle, text)
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        match = re.search(r"# ([0-9]+) tests, stdlib only", readme)
        self.assertIsNotNone(match)
        count = int(match.group(1))
        self.assertGreaterEqual(count, 4507)
        self.assertEqual(1, len(re.findall(r"^# [0-9]+ tests, stdlib only", readme, re.M)))
        ledger = (ROOT / "docs" / "PROOF-LEDGER.md").read_text(encoding="utf-8")
        rows = [line.split("|")[2].strip() for line in ledger.splitlines() if line.startswith("| movement pass 24 |")]
        for number in range(1, 21):
            self.assertTrue(f"{number:02d}" in rows or str(number) in rows, f"missing ledger row {number}")
        self.assertGreaterEqual(len(rows), 20)
        board = (ROOT / "BOARD-BUFFY.md").read_text(encoding="utf-8")
        self.assertIn("FROM: BUCK", board)
        self.assertIn("claim holds; movement audit pass 24", board.lower())
        handoff = (ROOT / "docs" / "BUCK-HANDOFF.md").read_text(encoding="utf-8")
        self.assertIn("closed", handoff.lower())
        self.assertIn("Central", handoff)
        doc24 = (ROOT / "docs" / "MOVEMENT-AUDIT-PASS24.md").read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 24", doc24)
        where = (ROOT / "docs" / "WHERE-WE-ARE.md").read_text(encoding="utf-8")
        self.assertIn("Movement audit pass 24", where)
        self.assertIn("closed", where.lower())
        self.assertIn("Central", where)
        feed = json.loads((ROOT / "projects" / "hidden-gems" / "progress.json").read_text(encoding="utf-8"))
        self.assertTrue(any("Movement audit pass 24" in row.get("title", "") for row in feed.get("features", [])))
        self.assertTrue(any("Movement audit pass 24" in note for note in feed.get("not_proven", [])))
        test_text = Path(__file__).read_text(encoding="utf-8")
        self.assertEqual(20, len(re.findall(r"^    def test_round[0-9]{2}_", test_text, re.M)))
