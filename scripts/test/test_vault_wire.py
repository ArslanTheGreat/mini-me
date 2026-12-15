"""Item 8: vault rules and the one PlayerMoves caller.

Runs the real Shared/Parkour.luau with luau for the 2.0 to 4.0 stud height window,
the jump plus forward trigger, the 0.45 s timer, captured direction and speed.
Static checks guard the client probe and the normal-jump fallback.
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
MOVES = SRC / "client" / "PlayerMoves.luau"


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


def run_luau(spec: str) -> tuple[int, str]:
    binary = luau_binary()
    if not binary:
        raise unittest.SkipTest("no luau binary: run bash scripts/setup_tools.sh luau")
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "spec.luau"
        path.write_text(spec, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    return run.returncode, (run.stdout + run.stderr).strip()


class VaultRulesTest(unittest.TestCase):
    def test_vault_numbers_and_window(self) -> None:
        text = strip_comments(PARKOUR.read_text(encoding="utf-8"))
        block = re.search(r"\bvault = \{([^}]+)\}", text, re.S).group(1)
        values = {}
        for key, raw in re.findall(r"(\w+) = (-?[\d.]+|true|false)", block):
            values[key] = raw == "true" if raw in ("true", "false") else float(raw)
        self.assertEqual(2.0, values["minHeight"])
        self.assertEqual(4.0, values["rise"])
        self.assertEqual(0.45, values["time"])
        self.assertEqual(0.6, values["cooldown"])
        self.assertEqual(24.0, values["speed"])
        self.assertEqual(16.0, values["minSpeed"])
        self.assertEqual(18.0, float(re.search(r"\bwalk = (\d+),", text).group(1)))
        self.assertEqual(26.0, float(re.search(r"\bsprint = (\d+),", text).group(1)))
        self.assertIn("function Parkour.canVault(obstacle): boolean", text)

    def test_vault_accepts_only_a_flat_top_with_floor_behind(self) -> None:
        spec = parkour_body() + """
local P = Parkour
local function ok(extra)
  local o = { height = 3.0, distance = 2.0, clear = 5.0 }
  for k, v in pairs(extra or {}) do o[k] = v end
  return P.canVault(o)
end
assert(ok({ height = 2.0 }), "2.0 is the low edge")
assert(ok({ height = 4.0 }), "4.0 is the high edge")
assert(ok({ flat = true, floorBehind = true }), "flat top and floor behind")
assert(not ok({ height = 1.99 }), "below 2.0 rejected")
assert(not ok({ height = 4.01 }), "above 4.0 rejected")
assert(not ok({ distance = 5.01 }), "past reach rejected")
assert(not ok({ clear = 4.49 }), "blocked top rejected")
assert(not ok({ flat = false }), "sloped top rejected")
assert(not ok({ floorBehind = false }), "missing floor behind rejected")
print("VAULT RULES OK")
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("VAULT RULES OK", out)

    def test_jump_forward_starts_vault_and_stick_takes_over(self) -> None:
        spec = parkour_body() + """
local P = Parkour
local dt = 1/60
local obs = { height = 3.0, distance = 2.0, clear = 5.0, flat = true, floorBehind = true }

-- no jump: the old automatic vault is gone.
local st = P.new()
local plan = P.step(st, { grounded = true, forward = true, speed = 18, move = { x = 0, z = -1 }, obstacle = obs }, dt)
assert(plan.mode == "ground", "vault must need the jump press, got " .. tostring(plan.mode))
assert(plan.allowedJump == true, "normal jump stays allowed")

-- jump without forward: no vault either.
st = P.new()
plan = P.step(st, { grounded = true, jump = true, speed = 18, obstacle = obs }, dt)
assert(plan.mode == "ground", "vault must need forward, got " .. tostring(plan.mode))

-- one jump and forward: walk 18 becomes vault 24, height is the obstacle height.
st = P.new()
plan = P.step(st, { grounded = true, forward = true, jump = true, speed = 18,
  move = { x = 0, z = -1 }, obstacle = obs }, dt)
assert(plan.mode == "vault", "no vault: " .. tostring(plan.mode))
assert(plan.speed == 24, "walk 18 vault speed must be 24, got " .. tostring(plan.speed))
assert(plan.vaultHeight == 3.0, "vault must read the obstacle height, got " .. tostring(plan.vaultHeight))
assert(plan.dir.z == -1 and plan.dir.x == 0, "direction must be captured at the start")

-- 26 more frames stay vaulting even when steering sideways; the captured direction holds.
for i = 1, 26 do
  plan = P.step(st, { grounded = true, forward = true, speed = 18,
    move = { x = 1, z = 0 }, obstacle = obs }, dt)
  assert(plan.mode == "vault", string.format("left vault at frame %d", i))
  assert(plan.dir.x == 0 and plan.dir.z == -1, string.format("steering changed vault at frame %d", i))
  assert(plan.speed == 24, "vault speed must stay 24")
end
-- The 27th frame after the start ends it: 27 * 1/60 = 0.45 s.
plan = P.step(st, { grounded = true, forward = true, speed = 18, move = { x = 1, z = 0 } }, dt)
assert(plan.mode == "ground" and plan.ended == "vault",
  "vault must end after 0.45 s: " .. tostring(plan.mode) .. " / " .. tostring(plan.ended))
assert(st.height == 0, "height returns to zero on landing")
print("VAULT STATE OK frames=27 time=0.4500 walk_speed=24")

-- sprint 26 keeps its speed instead of dropping to 24.
st = P.new()
plan = P.step(st, { grounded = true, forward = true, jump = true, speed = 26,
  move = { x = 0, z = -1 }, obstacle = obs }, dt)
assert(plan.mode == "vault" and plan.speed == 26, "sprint vault must keep 26, got " .. tostring(plan.speed))

-- 4.0 stud obstacle is carried too.
st = P.new()
plan = P.step(st, { grounded = true, forward = true, jump = true, speed = 18,
  move = { x = 0, z = -1 }, obstacle = { height = 4.0, distance = 2.0, clear = 5.0, flat = true, floorBehind = true } }, dt)
assert(plan.mode == "vault" and plan.vaultHeight == 4.0, "4.0 obstacle vault")

-- cooldown blocks a second vault until 0.6 s passes.
local jump = { grounded = true, forward = true, jump = true, speed = 18,
  move = { x = 0, z = -1 }, obstacle = obs }
st = P.new()
P.step(st, jump, dt)
for _ = 1, 27 do P.step(st, { grounded = true, forward = true, speed = 18 }, dt) end
plan = P.step(st, jump, dt)
assert(plan.mode ~= "vault", "second vault must wait for the 0.6 s cooldown")
for _ = 1, 10 do P.step(st, { grounded = true, forward = true, speed = 18 }, dt) end
plan = P.step(st, jump, dt)
assert(plan.mode == "vault", "vault must return after the cooldown")
print("VAULT COOLDOWN OK")
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("VAULT STATE OK frames=27 time=0.4500 walk_speed=24", out)
        self.assertIn("VAULT COOLDOWN OK", out)

    def test_rejected_or_normal_jump_paths_do_not_vault(self) -> None:
        spec = parkour_body() + """
local P = Parkour
local dt = 1/60
local function run(obs)
  local st = P.new()
  return P.step(st, { grounded = true, forward = true, jump = true, speed = 18,
    move = { x = 0, z = -1 }, obstacle = obs }, dt)
end
assert(run(nil).mode == "ground", "no obstacle: normal jump, no vault")
assert(run({ height = 3.0, distance = 2.0, clear = 4.0 }).mode == "ground", "blocked top must not vault")
assert(run({ height = 3.0, distance = 2.0, clear = 5.0, floorBehind = false }).mode == "ground",
  "nothing behind must not vault")
assert(run({ height = 1.5, distance = 2.0, clear = 5.0 }).mode == "ground", "too low must not vault")
assert(run({ height = 5.0, distance = 2.0, clear = 5.0 }).mode == "ground", "too high must not vault")
-- a valid wall beside the obstacle still climbs when jump is not pressed, but the jump vault wins.
local wall = { distance = 2.0, normal = { x = -1, y = 0, z = 0 }, top = 3.0 }
local st = P.new()
local plan = P.step(st, { grounded = true, forward = true, speed = 18, wall = wall,
  move = { x = 1, z = 0 } }, dt)
assert(plan.mode == "climb", "climb must still work without jump, got " .. tostring(plan.mode))
st = P.new()
plan = P.step(st, { grounded = true, forward = true, jump = true, speed = 18, wall = wall,
  move = { x = 1, z = 0 }, obstacle = { height = 3.0, distance = 2.0, clear = 5.0, flat = true, floorBehind = true } }, dt)
assert(plan.mode == "vault", "jump vault must win over climb, got " .. tostring(plan.mode))
print("VAULT REJECTIONS OK")
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("VAULT REJECTIONS OK", out)

    def test_clear_resets_vault_state(self) -> None:
        spec = parkour_body() + """
local P = Parkour
local st = P.new()
P.step(st, { grounded = true, forward = true, jump = true, speed = 18,
  move = { x = 0, z = -1 }, obstacle = { height = 3.0, distance = 2.0, clear = 5.0 } }, 1/60)
assert(st.mode == "vault" and st.vaultHeight == 3.0 and st.vaultDir ~= nil)
assert(P.clear(st) == true)
assert(st.mode == "ground" and st.vaultHeight == nil and st.vaultDir == nil)
print("VAULT CLEAR OK")
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("VAULT CLEAR OK", out)


class VaultCallerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.raw = MOVES.read_text(encoding="utf-8")
        self.moves = strip_comments(self.raw)

    def test_one_parkour_caller_and_one_probe(self) -> None:
        self.assertEqual(1, self.moves.count("Parkour.step("))
        self.assertEqual(1, self.moves.count("Parkour.new()"))
        self.assertIn("local function probeVault(hum, root, character)", self.moves)
        self.assertIn("Parkour.canVault(probe)", self.moves)
        self.assertIn("Parkour.canVault(obstacle)", self.moves)

    def test_jump_cancels_only_for_a_valid_vault(self) -> None:
        # The default jump is cancelled only inside the valid-obstacle guard; a rejected probe leaves
        # hum.Jump untouched so the normal jump happens.
        jump_block = self.moves.split("UserInputService.JumpRequest:Connect(function()", 1)[1]
        jump_block = jump_block.split("if hum:GetState() ~= Enum.HumanoidStateType.Freefall", 1)[0]
        self.assertIn("local obstacle = root and probeVault(hum, root, character)", jump_block)
        self.assertIn("if obstacle and Parkour.canVault(obstacle) and (parkour.cooldown.vault or 0) <= 0 then", jump_block)
        guarded = jump_block.split("if obstacle and Parkour.canVault(obstacle)", 1)[1]
        self.assertIn("hum.Jump = false", guarded)
        before = jump_block.split("if obstacle and Parkour.canVault(obstacle)", 1)[0]
        self.assertNotIn("hum.Jump = false", before, "invalid vault must not cancel the jump")

    def test_probe_checks_flat_top_clearance_and_floor_behind(self) -> None:
        probe = self.moves.split("local function probeVault(hum, root, character)", 1)[1]
        probe = probe.split("UserInputService.JumpRequest:Connect", 1)[0]
        self.assertIn("topHit.Normal.Y >= 0.95", probe, "flat top check")
        self.assertIn("V.rise + 2.0", probe, "obstacle height probe")
        self.assertIn("V.clear + 0.5", probe, "clear air above the top")
        self.assertIn("V.forward", probe, "landing floor behind probe")
        self.assertIn("behind.Normal.Y >= 0.95", probe, "floor behind must be flat")
        self.assertIn("floorBehind = floorBehind", probe)
        self.assertIn("flat = flatTop", probe)
        self.assertNotIn("HipHeight", probe)
        self.assertNotIn("RigType", probe)
        self.assertNotIn("BlockyBody", probe)

    def test_vault_motion_runs_for_the_config_time_and_keeps_plan_speed(self) -> None:
        self.assertIn("duration = math.max(Parkour.CFG.vault.time, 1e-3)", self.moves)
        self.assertIn("parkourVault.speed", self.moves)
        self.assertIn("plan.ended == \"vault\"", self.moves)
        self.assertIn("if action or vaulting then", self.moves)
        self.assertIn("speed = plan.speed", self.moves)
        self.assertIn("HG_Vault", self.moves)
        self.assertIn("HG_VaultHeight", self.moves)
        # One WalkSpeed writer, one camera read, base walk/sprint unchanged.
        self.assertEqual(1, self.moves.count("hum.WalkSpeed ="))
        self.assertEqual(1, self.moves.count("workspace.CurrentCamera"))
        self.assertIn("local WALK_SPEED = Config.walkSpeed or 18", self.moves)
        self.assertIn("local SPRINT_SPEED = Config.sprintSpeed or 26", self.moves)

    def test_no_rig_or_blocky_body_change_for_vault(self) -> None:
        code = self.moves
        for forbidden in ("RigType", "BlockyBody", "Motor6D", "HipHeight", ".Size =", "StarterCharacter"):
            self.assertNotIn(forbidden, code, forbidden)


if __name__ == "__main__":
    unittest.main()
