"""R6 stance visuals: crouch/prone visibly lower the body, stand restores the rest pose.

Runs the real Shared/StancePose.luau and Shared/Parkour.luau with the luau binary, then checks the
client/StancePoseRunner.luau writer: after the Animator in BindToRenderStep, after MoveFeel, using
HipHeight and the R6 RootJoint/hips, with the exact base C0/Transform/HipHeight restored on stand.
No engine, no place and no dummy rig are used.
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
STANCE = SRC / "shared" / "StancePose.luau"
PARKOUR = SRC / "shared" / "Parkour.luau"
RUNNER = SRC / "client" / "StancePoseRunner.luau"
LINK = SRC / "client" / "BetaClientLink.luau"
MOVES = SRC / "client" / "PlayerMoves.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def module_body(path: pathlib.Path, name: str) -> str:
    text = path.read_text(encoding="utf-8")
    return re.sub(rf"\nreturn {name}\s*$", "", text)


def run_luau(spec: str) -> tuple[int, str]:
    binary = luau_binary()
    if not binary:
        raise unittest.SkipTest("no luau binary: run bash scripts/setup_tools.sh luau")
    with tempfile.TemporaryDirectory() as folder:
        path = pathlib.Path(folder) / "spec.luau"
        path.write_text(spec, encoding="utf-8")
        run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
    return run.returncode, (run.stdout + run.stderr).strip()


class StancePoseNumbersTest(unittest.TestCase):
    def test_stand_crouch_prone_heights_and_clearance(self) -> None:
        spec = module_body(STANCE, "StancePose") + """
local S = StancePose
local stand = S.metrics("stand")
local crouch = S.metrics("crouch")
local prone = S.metrics("prone")

-- stand is the exact stock R6 rest pose and every offset is zero.
assert(math.abs(stand.height - S.REST_HEIGHT) < 1e-6, "stand rest height must be 5.0, got " .. tostring(stand.height))
assert(math.abs(stand.rootY - 3.0) < 1e-6 and math.abs(stand.torsoY - 3.0) < 1e-6, "stand root/torso centre 3.0")
local rest = S.get("stand")
assert(rest.hipOffset == 0 and rest.torsoPitch == 0 and rest.hipBend == 0 and rest.neckPitch == 0,
  "stand must leave every pose offset zero")

-- crouch lowers the root and torso and reads clearly below stand.
assert(crouch.rootY < stand.rootY - 1.0, "crouch root must drop, got " .. tostring(crouch.rootY))
assert(crouch.torsoY < stand.torsoY - 1.0, "crouch torso must drop, got " .. tostring(crouch.torsoY))
assert(crouch.height < stand.height - 1.0, "crouch height must drop, got " .. tostring(crouch.height))
assert(crouch.height < 4.0 and crouch.height > 3.0, "crouch near 3.2-3.6 studs, got " .. tostring(crouch.height))
assert(crouch.legBottom >= 0 and crouch.torsoBottom >= 0, "crouch parts stay above the floor")

-- prone is lower than crouch: body and legs lie low, not standing.
assert(prone.rootY < crouch.rootY - 0.5, "prone root must be lower than crouch")
assert(prone.torsoY < crouch.torsoY - 0.5, "prone torso must be lower than crouch")
assert(prone.height < crouch.height - 1.5, "prone must be clearly lower than crouch")
assert(prone.height <= 1.5, "prone head stays low, got " .. tostring(prone.height))
assert(prone.legBottom >= 0 and prone.torsoBottom >= 0, "prone parts stay above the floor")
assert(S.metrics("unknown").stance == "stand" and S.metrics("unknown").height == stand.height,
  "unknown stance falls back to stand")

print(string.format("STANCE HEIGHTS OK stand=%.2f crouch=%.2f prone=%.2f root=%.2f/%.2f/%.2f",
  stand.height, crouch.height, prone.height, stand.rootY, crouch.rootY, prone.rootY))
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("STANCE HEIGHTS OK", out)

    def test_climb_from_crouch_and_standing_from_prone_still_work(self) -> None:
        spec = module_body(PARKOUR, "Parkour") + """
local P = Parkour
local dt = 1/60
local wall = { distance = 2.5, normal = { x = 0, y = 0, z = -1 }, top = 8.0 }

-- holding forward into a wall climbs from crouch.
local st = P.new()
local plan = P.step(st, { grounded = true, speed = 18, stance = "crouch" }, dt)
assert(plan.mode == "crouch" and plan.stance == "crouch", "must reach crouch first")
plan = P.step(st, { grounded = true, forward = true, wall = wall, speed = 18, stance = "crouch" }, dt)
assert(plan.mode == "climb" and plan.climbPhase == "climb", "climb from crouch failed: " .. tostring(plan.mode))
assert(plan.stance == "stand" and plan.speed == 10, "climb takes over and stands the pose")

-- the same climb from prone works.
local prone = P.new()
plan = P.step(prone, { grounded = true, speed = 18, stance = "prone" }, dt)
assert(plan.mode == "prone" and plan.speed == 6, "must reach prone first")
plan = P.step(prone, { grounded = true, forward = true, wall = wall, speed = 18, stance = "prone" }, dt)
assert(plan.mode == "climb" and plan.climbPhase == "climb", "climb from prone failed: " .. tostring(plan.mode))
assert(plan.stance == "stand", "climb from prone must not keep the prone pose")

-- standing up from prone returns ground, stand and the base walk speed.
local up = P.new()
plan = P.step(up, { grounded = true, speed = 18, stance = "prone" }, dt)
assert(plan.mode == "prone" and plan.stanceHeight == 1.0)
plan = P.step(up, { grounded = true, speed = 18, stance = "stand" }, dt)
assert(plan.mode == "ground" and plan.stance == "stand", "stand from prone failed: " .. tostring(plan.mode))
assert(plan.speed == 18 and plan.stanceHeight == 0 and plan.stamina == 0, "stand restores base speed and height 0")
print("STANCE TRANSITIONS OK")
"""
        code, out = run_luau(spec)
        self.assertEqual(0, code, out)
        self.assertIn("STANCE TRANSITIONS OK", out)


class StancePoseWriterTest(unittest.TestCase):
    def setUp(self) -> None:
        self.runner_raw = RUNNER.read_text(encoding="utf-8")
        self.runner = strip_comments(self.runner_raw)
        self.link = strip_comments(LINK.read_text(encoding="utf-8"))
        self.moves = strip_comments(MOVES.read_text(encoding="utf-8"))

    def test_writer_runs_after_the_animator_and_movefeel(self) -> None:
        self.assertIn('StancePoseRunner.RENDER_NAME = "HG_StancePose_R6"', self.runner)
        self.assertIn("StancePoseRunner.RENDER_PRIORITY = Enum.RenderPriority.Character.Value + 10", self.runner)
        self.assertIn("RunService:BindToRenderStep(StancePoseRunner.RENDER_NAME, StancePoseRunner.RENDER_PRIORITY", self.runner)
        match = re.search(r"StancePoseRunner\.RENDER_PRIORITY = Enum\.RenderPriority\.Character\.Value \+ (\d+)", self.runner)
        self.assertIsNotNone(match)
        self.assertGreaterEqual(int(match.group(1)), 10, "must run after MoveFeel's Character + 1 and Pickaxe's + 10")
        self.assertIn('Enum.RenderPriority.Character.Value + 1', strip_comments((SRC / "client" / "MoveFeel.luau").read_text(encoding="utf-8")))

    def test_r6_joints_hipheight_and_exact_stand_restore(self) -> None:
        self.assertIn("humanoid.RigType ~= Enum.HumanoidRigType.R6", self.runner)
        for joint in ('RootJoint = "root"', 'Neck = "neck"', '["Left Hip"] = "leftHip"', '["Right Hip"] = "rightHip"'):
            self.assertIn(joint, self.runner)
        self.assertIn("entry.humanoid.HipHeight = targetHip", self.runner)
        self.assertIn("entry.humanoid.HipHeight = entry.baseHipHeight", self.runner)
        self.assertIn("joint.C0 = base", self.runner)
        self.assertIn("joint.Transform = CFrame.identity", self.runner)
        self.assertIn("joints.root.C0 = pivotRotate(joints.root, base.root, -math.rad(row.torsoPitch))", self.runner)
        self.assertIn("joint.C0 = pivotRotate(joint, jointBase, math.rad(row.hipBend))", self.runner)
        # Stand does not rewrite anything unless a stance actually wrote it first.
        restore = self.runner[self.runner.index("local function restorePose(entry)"):self.runner.index("local function pivotRotate")]
        self.assertIn("if entry.humanoid and entry.humanoid.Parent and entry.wroteHip then", restore)
        self.assertIn("entry.wroteHip = false", restore)

    def test_reads_published_stance_and_climb_but_owns_no_input_or_speed(self) -> None:
        self.assertIn('player:GetAttribute("HG_Stance")', self.runner)
        self.assertIn('character:GetAttribute("HG_Stance")', self.runner)
        self.assertIn('player:GetAttribute("HG_Climb") == true', self.runner)
        for forbidden in ("HG_StanceRequest", "Enum.KeyCode", "WalkSpeed", "TextButton", "ImageButton",
                          "ScreenGui", "CameraOffset", "HumanoidRootPart.CFrame"):
            self.assertNotIn(forbidden, self.runner, "stance writer must not own " + forbidden)
        self.assertIn("require(script.Parent:WaitForChild(\"StancePoseRunner\", 20))", self.link)
        self.assertIn("local STANCE_NEXT = { stand = \"crouch\", crouch = \"prone\", prone = \"stand\" }", self.moves)
        self.assertEqual(1, self.moves.count("hum.WalkSpeed ="), "PlayerMoves stays the one speed writer")
        self.assertEqual(1, self.moves.count("Parkour.step("), "PlayerMoves stays the one Parkour caller")


if __name__ == "__main__":
    unittest.main()
