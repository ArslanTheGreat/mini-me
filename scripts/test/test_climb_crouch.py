"""Item 5 stages 1-2: climb, crouch and prone.

Runs the real Shared/Parkour.luau and Shared/SprintStamina.luau with the luau binary, then guards the
one caller in client/PlayerMoves.luau. No engine, no place and no rig are used.
"""

from __future__ import annotations

import pathlib
import re
import shutil
import subprocess
import tempfile
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
PARKOUR = SRC / "shared" / "Parkour.luau"
STAMINA = SRC / "shared" / "SprintStamina.luau"
MOVES = SRC / "client" / "PlayerMoves.luau"
BLOCKY = SRC / "server" / "BlockyBody.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def parkour_body() -> str:
    text = PARKOUR.read_text(encoding="utf-8")
    return re.sub(r"\nreturn Parkour\s*$", "", text)


def stamina_body() -> str:
    text = STAMINA.read_text(encoding="utf-8")
    return re.sub(r"\nreturn SprintStamina\s*$", "", text)


def run_luau(spec: str) -> tuple[int, str]:
    binary = luau_binary()
    if not binary:
        raise unittest.SkipTest("no luau binary: run bash scripts/setup_tools.sh luau")
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "spec.luau"
        path.write_text(spec, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    return run.returncode, (run.stdout + run.stderr).strip()


class ParkourRulesTest(unittest.TestCase):
    def test_config_numbers_are_exact_and_old_numbers_are_untouched(self) -> None:
        text = strip_comments(PARKOUR.read_text(encoding="utf-8"))

        def block(name: str) -> dict[str, float | bool]:
            match = re.search(rf"\b{name} = \{{([^}}]+)\}}", text, re.S)
            self.assertIsNotNone(match, f"missing Parkour.CFG.{name}")
            out: dict[str, float | bool] = {}
            for key, raw in re.findall(r"(\w+) = (-?[\d.]+|true|false)", match.group(1)):
                out[key] = raw == "true" if raw in ("true", "false") else float(raw)
            return out

        self.assertEqual(18.0, float(re.search(r"\bwalk = (\d+),", text).group(1)))
        self.assertEqual(26.0, float(re.search(r"\bsprint = (\d+),", text).group(1)))
        climb = block("climb")
        crouch = block("crouch")
        prone = block("prone")
        self.assertEqual(10.0, climb["speed"])
        self.assertEqual(10.0, climb["maxTilt"])
        self.assertEqual(3.0, climb["reach"])
        self.assertEqual(8.0, climb["maxTop"])
        self.assertEqual(0.60, climb["climbTime"])
        self.assertEqual(0.25, climb["mantleTime"])
        self.assertEqual(1.25, climb["stamina"])
        self.assertEqual(3.2, crouch["height"])
        self.assertEqual(10.0, crouch["speed"])
        self.assertEqual(0.5, crouch["stamina"])
        self.assertEqual(1.0, prone["height"])
        self.assertEqual(6.0, prone["speed"])
        self.assertEqual(0.75, prone["stamina"])
        for table in (climb, crouch, prone):
            self.assertTrue(table["on"], "the three Item 5 flags start on")

    def test_climb_wall_rules(self) -> None:
        spec = parkour_body() + """
local P = Parkour
local function ok(w) return P.canClimb(w) end
assert(ok({ distance = 3.0, normal = { x = 0, y = 0, z = -1 }, top = 8.0 }), "3.0 / 8.0 / vertical accepted")
assert(ok({ distance = 1.5, normal = { x = 0, y = 0.1736, z = -0.9848 }, top = 4.0 }), "9.999 deg accepted")
assert(not ok({ distance = 3.01, normal = { x = 0, y = 0, z = -1 }, top = 4.0 }), "past reach rejected")
assert(not ok({ distance = 2.0, normal = { x = 0, y = 0, z = -1 }, top = 8.01 }), "top over 8 rejected")
assert(not ok({ distance = 2.0, normal = { x = 0, y = 0, z = -1 }, top = 0.0 }), "top at feet rejected")
assert(not ok({ distance = 2.0, normal = { x = 0, y = 0.2, z = -0.9798 }, top = 4.0 }), "over 10 deg rejected")
assert(not ok({ distance = -1, normal = { x = 0, y = 0, z = -1 }, top = 4.0 }), "negative distance rejected")
print("WALLS OK")
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("WALLS OK", out)

    def test_climb_state_machine_timing_takeover_and_endings(self) -> None:
        spec = parkour_body() + """
local P = Parkour
local wall = { distance = 2.5, normal = { x = 0, y = 0, z = -1 }, top = 8.0 }
local dt = 1/60

-- one held forward starts climb; no move vector or second press is needed to finish.
local st = P.new()
local plan = P.step(st, { grounded = true, forward = true, wall = wall, speed = 18 }, dt)
assert(plan.mode == "climb" and plan.climbPhase == "climb", "not climbing: " .. tostring(plan.mode))
assert(plan.speed == 10 and plan.lift == 10, "climb must be 10 studs/s up")
assert(plan.stamina == 1.25 and plan.staminaScale == 1.25, "climb stamina must be 1.25x sprint")
assert(plan.stance == "stand" and plan.allowedJump == false, "climb is not a stance and takes jump away")
-- 35 more frames keep the 0.60 s climb; the 36th frame after the start switches to mantle.
for i = 1, 35 do
  plan = P.step(st, { grounded = true, forward = true, speed = 18 }, dt)
  assert(plan.mode == "climb", string.format("left climb at frame %d", i))
end
plan = P.step(st, { grounded = true, forward = true, speed = 18 }, dt)
assert(plan.mode == "mantle" and plan.climbPhase == "mantle", "no mantle at 0.60 s: " .. tostring(plan.mode))
assert(plan.lift == 8, "mantle must cover the last 2 studs in 0.25 s, got " .. tostring(plan.lift))
assert(plan.climbForward == 10, "mantle forward speed must be distance / 0.25")
-- 14 more frames keep the 0.25 s mantle; the 15th frame after the switch ends it.
for i = 1, 14 do
  plan = P.step(st, { grounded = true, forward = true, speed = 18 }, dt)
  assert(plan.mode == "mantle", string.format("left mantle at frame %d", i))
end
plan = P.step(st, { grounded = true, forward = true, speed = 18 }, dt)
assert(plan.mode == "ground" and plan.ended == "climb", "climb must end after 0.60 + 0.25 s")

-- releasing forward ends climb at once.
local rel = P.new()
P.step(rel, { grounded = true, forward = true, wall = wall, speed = 18 }, dt)
plan = P.step(rel, { grounded = true, forward = false, speed = 18 }, dt)
assert(plan.mode == "ground" and plan.ended == "climb", "release must end climb")

-- jump ends climb at once, and no jump lift is added by the rules.
local jmp = P.new()
P.step(jmp, { grounded = true, forward = true, wall = wall, speed = 18 }, dt)
plan = P.step(jmp, { grounded = true, forward = true, jump = true, speed = 18 }, dt)
assert(plan.mode == "ground" and plan.ended == "climb", "jump must end climb")
assert(plan.jump == false and plan.lift == 0, "climb cancel adds no lift")

-- not forward, a rejected wall and a bad top do not start.
local no = P.new()
assert(P.step(no, { grounded = true, forward = false, wall = wall, speed = 18 }, dt).mode == "ground")
assert(P.step(no, { grounded = true, forward = true, wall = { distance = 3.1, normal = { x = 0, y = 0, z = -1 }, top = 4 }, speed = 18 }, dt).mode == "ground")
assert(P.step(no, { grounded = true, forward = true, wall = { distance = 2.0, normal = { x = 0, y = 0, z = -1 }, top = 8.1 }, speed = 18 }, dt).mode == "ground")

-- clear wipes climb and stance.
P.clear(rel)
assert(rel.mode == "ground" and rel.stance == "stand" and rel.phase == nil and rel.climbTop == nil)
print("CLIMB OK")
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("CLIMB OK", out)

    def test_stance_numbers_speeds_heights_and_requests(self) -> None:
        spec = parkour_body() + """
local P = Parkour
local dt = 1/60
local st = P.new()
local plan = P.step(st, { grounded = true, speed = 18, sprint = true, stance = "crouch" }, dt)
assert(plan.mode == "crouch" and plan.stance == "crouch", "no crouch: " .. tostring(plan.mode))
assert(plan.speed == 10, "crouch speed must be 10, got " .. tostring(plan.speed))
assert(plan.height == 3.2 and plan.stanceHeight == 3.2, "crouch height must be 3.2")
assert(plan.stamina == 0.5 and plan.staminaScale == 0.5, "crouch stamina must be 0.5x sprint")
assert(plan.allowedJump == true, "crouch keeps ground jump")
-- request nil keeps the stance
plan = P.step(st, { grounded = true, speed = 18 }, dt)
assert(plan.mode == "crouch" and plan.speed == 10 and plan.height == 3.2)
-- prone from crouch
plan = P.step(st, { grounded = true, speed = 18, stance = "prone" }, dt)
assert(plan.mode == "prone" and plan.stance == "prone")
assert(plan.speed == 6, "prone speed must be 6, got " .. tostring(plan.speed))
assert(plan.height == 1.0 and plan.stanceHeight == 1.0, "prone height must be 1.0")
assert(plan.stamina == 0.75, "prone stamina must be 0.75x sprint")
assert(plan.allowedJump == true, "prone keeps grounded jump")
-- stand returns the base speed and height 0
plan = P.step(st, { grounded = true, speed = 26, stance = "stand" }, dt)
assert(plan.mode == "ground" and plan.stance == "stand")
assert(plan.speed == 26 and plan.height == 0 and plan.stanceHeight == 0 and plan.stamina == 0)
-- the other inputs are ignored by stance: move still gives a direction
plan = P.step(st, { grounded = true, speed = 26, sprint = true, stance = "prone", move = { x = 0, z = -1 } }, dt)
assert(plan.mode == "prone" and plan.speed == 6 and plan.dir.z == -1)
-- a request while crouch flag is off falls back to stand
P.CFG.crouch.on = false
st = P.new()
plan = P.step(st, { grounded = true, speed = 18, stance = "crouch" }, dt)
assert(plan.mode == "ground" and plan.stance == "stand" and plan.speed == 18)
P.CFG.prone.on = false
plan = P.step(st, { grounded = true, speed = 18, stance = "prone" }, dt)
assert(plan.mode == "ground" and plan.stance == "stand")
print("STANCE OK")
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("STANCE OK", out)

    def test_every_parkour_flag_off_still_does_nothing(self) -> None:
        spec = parkour_body() + """
local P = Parkour
for _, name in ipairs({ "slide", "slideJump", "roll", "vault", "dash", "boost", "wallRun",
  "climb", "crouch", "prone" }) do
  P.CFG[name].on = false
end
assert(P.anyOn() == false, "anyOn must be false when every flag is off")
local st = P.new()
local plan = P.step(st, { grounded = true, speed = 26, sprint = true, jump = true, dive = true,
  dash = true, boost = true, forward = true, stance = "prone",
  wall = { distance = 2, normal = { x = 0, y = 0, z = -1 }, top = 4 },
  obstacle = { height = 2, distance = 1, clear = 9 } }, 1/60)
assert(plan.mode == "off", "mode must be off")
assert(plan.speed == 26 and plan.height == 0 and plan.stance == "stand" and plan.stamina == 0)
assert(st.mode == "ground" and st.stance == "stand" and st.t == 0 and st.height == 0, "state changed while off")
print("OFF OK")
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("OFF OK", out)


class StaminaCostTest(unittest.TestCase):
    def test_climb_and_stance_stamina_multipliers_keep_sprint_numbers(self) -> None:
        text = strip_comments(STAMINA.read_text(encoding="utf-8"))
        self.assertEqual(8.0, float(re.search(r"sprintSeconds = ([\d.]+)", text).group(1)))
        self.assertEqual(6.0, float(re.search(r"refillSeconds = ([\d.]+)", text).group(1)))
        self.assertEqual(0.6, float(re.search(r"pauseSeconds = ([\d.]+)", text).group(1)))
        self.assertEqual(18.0, float(re.search(r"walkSpeed = ([\d.]+)", text).group(1)))
        self.assertEqual(26.0, float(re.search(r"sprintSpeed = ([\d.]+)", text).group(1)))
        spec = stamina_body() + """
local S = SprintStamina
local dt = 1/60
local function drainTime(scale)
  local st = S.new()
  local frames = 0
  while st.value > 0 and frames < 5000 do
    S.spend(st, dt, scale)
    frames += 1
  end
  return frames * dt, st
end
local climbTime, climb = drainTime(1.25)
assert(math.abs(climbTime - 6.4) < 0.02, string.format("climb %.3f s", climbTime))
assert(climb.exhausted == true and climb.value == 0, "climb empty must lock")
local crouchTime = drainTime(0.5)
assert(math.abs(crouchTime - 16.0) < 0.02, string.format("crouch %.3f s", crouchTime))
local proneTime = drainTime(0.75)
assert(math.abs(proneTime - 10.6667) < 0.02, string.format("prone %.3f s", proneTime))
-- one second at each scale leaves the expected share of the 8 s bar
local st = S.new()
S.spend(st, 1.0, 1.25)
assert(math.abs(st.value - (1 - 1.25 / 8.0)) < 1e-6)
st = S.new()
S.spend(st, 1.0, 0.5)
assert(math.abs(st.value - (1 - 0.5 / 8.0)) < 1e-6)
st = S.new()
S.spend(st, 1.0, 0.75)
assert(math.abs(st.value - (1 - 0.75 / 8.0)) < 1e-6)
-- spend is a held action: it never refills and never calls itself a sprint frame
st = S.new()
st.value = 0.5
for _ = 1, 120 do S.spend(st, dt, 0.5) end
assert(math.abs(st.value - (0.5 - 2.0 * 0.5 / 8.0)) < 0.002)
assert(st.sprinting == false, "spend must not mark a sprint frame")
-- normal sprint is still exactly 8.0 s
local sp = S.new()
for _ = 1, 480 do assert(S.step(sp, true, dt) == true) end
assert(sp.value == 0 and sp.exhausted == true, "sprint must still drain in 8.0 s")
print("COST OK")
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("COST OK", out)


class CallerWiringTest(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = MOVES.read_text(encoding="utf-8")
        self.moves = strip_comments(self.raw)
        self.parkour = PARKOUR.read_text(encoding="utf-8")
        self.stamina = STAMINA.read_text(encoding="utf-8")

    def test_parkour_has_no_roblox_globals(self) -> None:
        code = strip_comments(self.parkour)
        for forbidden in ("game:", "workspace", "Instance", "Vector3", "CFrame", "Enum.", "task."):
            self.assertNotIn(forbidden, code, "Parkour must stay rules-only, found " + forbidden)

    def test_player_moves_is_the_one_parkour_caller(self) -> None:
        self.assertIn('require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("Parkour"))', self.moves)
        self.assertEqual(1, self.moves.count("Parkour.new()"), "one Parkour state per client")
        self.assertEqual(1, self.moves.count("Parkour.step("), "Parkour.step must have one call site")
        self.assertIn("Parkour.clear(parkour)", self.moves)

    def test_stance_control_is_exposed_and_attributes_are_published(self) -> None:
        self.assertIn('player:GetAttribute("HG_StanceRequest")', self.moves)
        self.assertIn("_G.HG_stance = requestStance", self.moves)
        self.assertIn('player:SetAttribute("HG_Stance", stance)', self.moves)
        self.assertIn('player:SetAttribute("HG_StanceHeight", height)', self.moves)
        self.assertIn('player:SetAttribute("HG_StanceSpeed", speed)', self.moves)
        self.assertIn('player:SetAttribute("HG_StanceStamina", staminaScale)', self.moves)
        self.assertIn('player:SetAttribute("HG_Climb", climbing)', self.moves)
        self.assertIn('player:SetAttribute("HG_ClimbPhase", phase)', self.moves)

    def test_player_moves_keeps_walk_sprint_turn_camera_wind_and_one_speed_write(self) -> None:
        self.assertIn("local WALK_SPEED = Config.walkSpeed or 18", self.moves)
        self.assertIn("local SPRINT_SPEED = Config.sprintSpeed or 26", self.moves)
        self.assertIn("local BURST_SPEED = SPRINT_SPEED", self.moves)
        self.assertNotIn("BURST_SPEED = SPRINT_SPEED + 3", self.moves)
        self.assertEqual(1, self.moves.count("workspace.CurrentCamera"),
                         "camera reads only the unchanged sprint dot")
        self.assertEqual(1, self.moves.count("hum.WalkSpeed ="),
                         "PlayerMoves stays the one WalkSpeed writer")
        self.assertIn("local want = wantsSprint and staminaSprint", self.moves)
        self.assertIn("local staminaSprint = SprintStamina.step(stamina, wantsSprint, dt)", self.moves)
        self.assertIn("SprintStamina.spend(stamina, dt or 0, plan.stamina or 0)", self.moves)
        self.assertNotIn("SprintWind", self.moves)
        self.assertNotIn("MoveFeel", self.moves)
        self.assertNotIn("MovePose", self.moves)

    def test_rig_and_blocky_body_are_not_needed_or_touched(self) -> None:
        code = strip_comments(self.moves)
        for forbidden in ("RigType", "BlockyBody", "Motor6D", "HipHeight", ".Size =", "StarterCharacter"):
            self.assertNotIn(forbidden, code, "the stance/climb caller must not depend on the rig: " + forbidden)
        # The shared rules only carry numbers; BlockyBody stays untouched by this change.
        self.assertNotIn("BlockyBody", strip_comments(self.parkour))
        self.assertNotIn("RigType", strip_comments(self.parkour))


if __name__ == "__main__":
    unittest.main()
