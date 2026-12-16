"""Item 12 movement upgrade numbers and the no-write runner guard.

The MoveClip table and its pure pose maths stay tested with a small CFrame shim. MovePoseRunner must
never apply them to a player rig: the stock R6 walk and run clips own every limb joint now, and
writing Hip, Shoulder or RootJoint C0 is what folded the legs through the torso in Play.

No Studio and no playtest.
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
MOVECLIP = SRC / "shared" / "MoveClip.luau"
MOVERUNNER = SRC / "client" / "MovePoseRunner.luau"
MOVEPOSE = SRC / "shared" / "MovePose.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


def function_body(code: str, name: str) -> str:
    marker = "function MovePoseRunner.%s(" % name
    start = code.index(marker)
    end = code.index("\nend", start) + len("\nend")
    return code[start:end]


class MovementUpgradeSourceTest(unittest.TestCase):
    def setUp(self) -> None:
        self.clip = MOVECLIP.read_text(encoding="utf-8")
        self.clip_code = strip_comments(self.clip)
        self.runner = MOVERUNNER.read_text(encoding="utf-8")
        self.runner_code = strip_comments(self.runner)
        self.pose = MOVEPOSE.read_text(encoding="utf-8")

    def test_the_moveclip_math_flag_stays_on_but_the_runner_never_applies_it(self) -> None:
        self.assertIn("MoveClip.UPGRADE = true", self.clip_code)
        self.assertEqual(1, len(re.findall(r"MoveClip\.UPGRADE\s*=\s*(?:true|false)", self.clip_code)))
        self.assertNotIn("MoveClip.UPGRADE = false", self.clip_code)
        self.assertNotIn("MoveClip.UPGRADE == false", self.clip_code)
        self.assertIn("if MoveClip.UPGRADE == true then", self.clip_code)
        self.assertNotIn("MoveClip.UPGRADE", self.runner_code,
                         "the runner must not route the MoveClip pose onto the player rig")

    def test_runner_never_writes_a_limb_joint(self) -> None:
        for gone in ("MovePoseRunner.writeClip", "MovePoseRunner.writeUpgrade", "MovePoseRunner.prepareUpgrade",
                     "MovePoseRunner.stopTracks", "MovePoseRunner.releaseJoints", "MovePoseRunner.constraints",
                     "MovePoseRunner.JOINTS", "MovePoseRunner.BASE", "MovePoseRunner.ANIMATOR_GONE",
                     "MovePose.apply", "MovePose.bind", ".C0 =", ".Transform =", "MovePoseRunner.JOINT_CLIP"):
            self.assertNotIn(gone, self.runner_code, "the runner still writes the player rig: " + gone)
        self.assertIn('local _animate = character:FindFirstChild("Animate")', self.runner_code)

    def test_plan_numbers_are_present(self) -> None:
        block = self.clip_code[self.clip_code.index("MoveClip.UPGRADE_CFG"):self.clip_code.index("MoveClip.UPGRADE_NUMBERS")]
        for needle in ("hip = 30", "hip = 44", "knee = 64", "knee = 78", "ankle = 14", "ankle = 22",
                       "swing = 28", "swing = 40", "lean = 6", "lean = 16", "bounce = 0.14",
                       "bounce = 0.52", "twist = 8", "sideAngle = 18", "sideSpeed = 26",
                       "warp = 0.029", "overshoot = 0.05", "paceSpeed = 19", "paceSeconds = 0.15",
                       "settleSeconds = 0.20", 'cycleFrames = "24/18"'):
            self.assertIn(needle, block, "missing plan number: " + needle)
        cycle = self.clip_code[self.clip_code.index("MoveClip.CYCLE"):self.clip_code.index("MoveClip.NUMBERS")]
        self.assertRegex(cycle, r"walk = 24 / 30")
        self.assertRegex(cycle, r"run = 18 / 30")

    def test_locked_walk_speed_fov_and_wind_are_untouched(self) -> None:
        self.assertIn("MovePose.WALK_SPEED = 18", self.pose)
        self.assertIn("MovePose.SPRINT_SPEED = 26", self.pose)
        self.assertIn("MovePose.FOV = { base = 70, sprint = 78, seconds = 0.4, kick = 4, kickSeconds = 0.25 }", self.pose)
        self.assertNotIn("CurrentCamera", self.clip_code)
        self.assertNotIn("FOV", self.clip_code)
        tick = function_body(self.runner_code, "tick")
        self.assertNotIn(".C0", tick)
        self.assertNotIn(".Transform", tick)
        self.assertIn("MovePoseRunner.turn(runner, moveX, moveZ, dt)", tick)
        self.assertIn("MovePoseRunner.walkReverse(runner)", tick)

    def test_r6_only_no_new_parts_or_joints(self) -> None:
        self.assertNotIn("Instance.new", self.clip_code)
        start = self.clip_code.index("function MoveClip.upgradePose")
        end = self.clip_code.index("\nend", self.clip_code.index("return {", start)) + len("\nend")
        body = self.clip_code[start:end]
        keys = re.findall(r"^\s*(?:RootJoint|Neck|\[\"[^\"]+\"\])\s*=", body, re.M)
        self.assertEqual(6, len(keys), "upgrade pose must write the six R6 joints only")
        for bad in ("Knee", "Ankle", "Elbow", "UpperTorso", "LowerTorso"):
            self.assertNotIn('["' + bad, body)
            self.assertNotIn(bad + '"] =', body)

    def test_upgrade_proof_is_not_printed_or_applied_by_the_runner(self) -> None:
        for token in ("HG_HipSwing=30/44", "HG_FootReach=1.00/1.39", "HG_HipZ=12.5/18",
                      "HG_Lean=6/16", "HG_Twist=±8", "HG_Settle=0.20", "HG_CycleFrames=24/18",
                      "UPGRADE_PROOF"):
            self.assertNotIn(token, self.runner, "the runner still advertises the removed rig writer: " + token)

    def test_running_helpers_and_poses_when_present(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        source = self.clip.rsplit("return MoveClip", 1)[0]
        shim = """
local CFrame = {}
local CF = {}
CF.__index = CF
function CFrame.new(x, y, z)
\treturn setmetatable({ px = x or 0, py = y or 0, pz = z or 0, ax = 0, ay = 0, az = 0 }, CF)
end
function CFrame.Angles(x, y, z)
\treturn setmetatable({ px = 0, py = 0, pz = 0, ax = x or 0, ay = y or 0, az = z or 0 }, CF)
end
function CF.__mul(a, b)
\treturn setmetatable({ px = a.px, py = a.py, pz = a.pz, ax = b.ax, ay = b.ay, az = b.az }, CF)
end
CFrame.identity = CFrame.new()
"""
        body = """
local function near(a, b, eps)
\treturn math.abs(a - b) <= (eps or 1e-6)
end
local function deg(v)
\treturn math.deg(v)
end
local function keys(t)
\tlocal n = 0
\tfor _ in pairs(t) do n += 1 end
\treturn n
end

assert(MoveClip.UPGRADE == true, "flag must be ON")
assert(MoveClip.NUMBERS.walk.hip ~= MoveClip.UPGRADE_NUMBERS.walk.hip, "the old locked hip must not be the active one")
assert(near(MoveClip.sideAngle(1, 26), 18), "full sideways sprint angle")
assert(near(MoveClip.sideAngle(1, 18), 18 * 18 / 26), "sideways walk angle scales with speed")
assert(near(MoveClip.sideAngle(-1, 26), -18), "opposite side angle")
assert(MoveClip.sideAngle(0, 26) == 0, "straight forward angle is zero")
assert(MoveClip.sideAngle(1, 0) == 0, "rest angle is zero")
assert(near(MoveClip.sideAngle(1, 99), 18), "angle clamps at full sprint")

assert(near(MoveClip.swingAt(0.25), 1.05), "5% overshoot at full stride")
assert(near(MoveClip.swingAt(0.75), -1.05), "5% overshoot on the other side")
assert(near(MoveClip.swingAt(0), 0) and near(MoveClip.swingAt(0.5), 0), "zero at contact")
assert(MoveClip.settleScale(0) == 1 and MoveClip.settleScale(0.20) == 0, "settle endpoints")
local low = 0
for i = 1, 199 do
\tlocal v = MoveClip.settleScale(i / 1000)
\tif v < low then low = v end
end
assert(low < -0.04 and low > -0.07, "stop settle has one small overshoot past rest")

local walk = MoveClip.pose("walk", 0.25, { lat = 0, speed = 18, settleScale = 1 })
assert(keys(walk) == 6, "R6 joints only")
assert(near(deg(walk["Right Hip"].ax), 30 * 1.05), "walk hip 30 with overshoot")
assert(near(deg(walk["Left Hip"].ax), -30 * 1.05), "walk hip other side")
assert(near(deg(walk.RootJoint.ax), 6), "walk lean 6")
assert(near(deg(walk.RootJoint.ay), -8), "right contact twist -8")
assert(near(deg(walk["Left Hip"].ay), 8) and near(deg(walk["Right Hip"].ay), 8), "hips counter-rotate")
assert(near(deg(walk["Left Shoulder"].ax), 28 * 1.05), "walk shoulder swing 28")
assert(near(deg(walk["Right Shoulder"].ax), -28 * 1.05), "shoulders opposite")
assert(near(deg(walk["Left Shoulder"].az), 0) and near(deg(walk["Right Shoulder"].az), 0), "shoulder Z swing drops to 0")
local walkNoDir = MoveClip.pose("walk", 0.25, nil)
assert(near(deg(walkNoDir["Right Hip"].ax), 30 * 1.05), "upgrade apply without dir")

local leftContact = MoveClip.pose("walk", 0.75, { lat = 0, speed = 18, settleScale = 1 })
assert(near(deg(leftContact.RootJoint.ay), 8), "left contact twist +8")
assert(near(deg(leftContact["Left Hip"].ay), -8), "hips counter-rotate at left contact")

local side = MoveClip.pose("walk", 0.25, { lat = 1, speed = 26, settleScale = 1 })
assert(near(deg(side["Left Hip"].az), 18), "leading hip outward +18")
assert(near(deg(side["Right Hip"].az), -18), "trailing hip inward -18")
local sideBack = MoveClip.pose("walk", 0.75, { lat = 1, speed = 26, settleScale = 1 })
assert(near(deg(sideBack["Left Hip"].az), -18), "leading hip switches")
assert(near(deg(sideBack["Right Hip"].az), 18), "trailing hip switches")
local sideWalk = MoveClip.pose("walk", 0.25, { lat = 1, speed = 18, settleScale = 1 })
assert(near(deg(sideWalk["Left Hip"].az), 18 * 18 / 26, 1e-4), "walk sideways 12.5 rule")

local run = MoveClip.pose("run", 0.25, { lat = 0, speed = 26, settleScale = 1 })
assert(near(deg(run["Right Hip"].ax), 44 * 1.05), "run hip 44 with overshoot")
assert(near(deg(run.RootJoint.ax), 16), "run lean 16")
assert(near(deg(run["Left Shoulder"].ax), 40 * 1.05), "run shoulder swing 40")

local settling = MoveClip.pose("walk", 0.25, { lat = 1, speed = 18, settleScale = 0.5 })
assert(near(deg(settling["Left Hip"].ax), -30 * 1.05 * 0.5), "settle scales hip swing")
assert(near(deg(settling["Left Hip"].az), 18 * 18 / 26 * 0.5), "settle scales side angle")

local idle = MoveClip.pose("idle", 0, { lat = 1, speed = 26, settleScale = 0 })
assert(near(deg(idle.RootJoint.ax), 0) and near(deg(idle.RootJoint.ay), 0), "idle upright")
print("MOVEMENT UPGRADE ON OK")
"""
        spec = shim + source + "\n" + body
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "upgrade.spec.luau"
            path.write_text(spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        out = (run.stdout + run.stderr).strip()
        self.assertEqual(0, run.returncode, out)
        self.assertIn("MOVEMENT UPGRADE ON OK", out)


if __name__ == "__main__":
    unittest.main()
