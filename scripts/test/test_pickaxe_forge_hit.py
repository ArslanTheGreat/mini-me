"""Pass 336: the Forge-style stat-driven pickaxe hit (TEST ONLY).

The owner's decision: the swing animation is visual only, and the hit is stat-driven.
A swing at the contact frame lands one hit when the player is in range and the pickaxe
power meets the seam or ore requirement. The pick head position does not take part.

The real `Shared/PickaxeHit` and `Shared/PickaxeClip` modules run in Luau when a `luau`
binary is present; source checks pin the server wiring, the locked timing and pose
values, and the one-hit-per-click path. No Studio Play ran here: docs/R6-ACCEPTANCE.md
rows 7 and 10 stay OPEN for the real Play read.
"""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
SHARED = SRC / "shared"
SERVER = SRC / "server"
CLIENT = SRC / "client"
HIT = SHARED / "PickaxeHit.luau"
CLIP = SHARED / "PickaxeClip.luau"
SWING = SHARED / "PickaxeSwing.luau"
PICKAXE = SHARED / "Pickaxe.luau"
MINING = SERVER / "PhysicalMining.luau"
MINECLIENT = CLIENT / "MineLifeClient.luau"


def text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def code_only(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


LUAU_SPEC = r'''
local function near(a, b)
    return math.abs(a - b) < 1e-9
end

-- Timing is the locked clip: 30 fps, 20 frames, contact frame 7 = 7/30 s.
assert(PickaxeHit.FPS == 30 and PickaxeClip.FPS == 30, "30 fps")
assert(PickaxeHit.FRAMES == 20 and PickaxeHit.FRAMES == PickaxeClip.LENGTH_FRAMES, "20 frames")
assert(PickaxeHit.CONTACT_FRAME == 7 and PickaxeHit.CONTACT_FRAME == PickaxeClip.CONTACT_FRAME, "contact frame 7")
assert(near(PickaxeHit.CONTACT_TIME, 7 / 30) and near(PickaxeHit.CONTACT_TIME, PickaxeClip.CONTACT_TIME), "contact time")
assert(PickaxeHit.REACH == 13, "reach 13")
assert(near(PickaxeHit.FACING_MIN, 0.1), "swing arc facing 0.1")

-- Enough power, in range: the hit lands.
local ok, why = PickaxeHit.canHit(2, 2, 8, 0.9)
assert(ok == true and why == "hit", "tier 2 pick hits a tier 2 seam in range, got " .. tostring(why))
assert(PickaxeHit.canHit(5, 1, 13, 0.11) == true, "tier 5 pick hits a tier 1 seam at the reach edge")
assert(PickaxeHit.powerMeets(3, 2) == true, "tier 3 meets requirement 2")
assert(PickaxeHit.powerMeets(0, 1) == true, "power clamps to at least 1")

-- Not enough power: the hit does not land.
local no, whyNo = PickaxeHit.canHit(1, 2, 8, 0.9)
assert(no == false and whyNo == "power", "tier 1 pick bounces off a tier 2 seam, got " .. tostring(whyNo))
assert(PickaxeHit.powerMeets(2, 3) == false, "tier 2 is short of requirement 3")
assert(PickaxeHit.powerOf(2.9) == 2 and PickaxeHit.powerOf(-4) == 1 and PickaxeHit.powerOf(nil) == 1, "whole pick level")

-- In-range check: 13 and inside the forward arc lands; past 13 or behind the arc refuses.
assert(PickaxeHit.inRange(13, 1.0) == true, "13 studs in range")
assert(PickaxeHit.inRange(13.01, 1.0) == false, "13.01 studs out of range")
assert(PickaxeHit.inRange(5, 0.1) == false, "facing 0.1 is behind the arc edge")
assert(PickaxeHit.inRange(5, 0.11) == true, "facing 0.11 is inside the arc")
local farOk, farWhy = PickaxeHit.canHit(4, 1, 14, 1.0)
assert(farOk == false and farWhy == "range", "out of range refuses before power, got " .. tostring(farWhy))
local backOk, backWhy = PickaxeHit.canHit(4, 1, 5, 0.0)
assert(backOk == false and backWhy == "range", "behind the arc refuses, got " .. tostring(backWhy))

-- One hit per click: the real pattern state machine gives one start and one end in 20 frames,
-- ignores a second tap during the swing, and keeps contact on frame 7.
local dt = 1 / 30
local state = PickaxeClip.newPattern()
local action, stage = PickaxeClip.patternTap(state)
assert(action == "start" and stage == 1, "one tap starts one swing")
local busy, busyStage = PickaxeClip.patternTap(state)
assert(busy == "ignore" and busyStage == 1, "a second tap during the swing cannot chain a hit")
local ends = 0
for frame = 1, 20 do
    local step = PickaxeClip.patternStep(state, dt)
    if step == "end" then
        ends += 1
        assert(frame == 20, "the swing ends on frame 20")
    end
end
assert(ends == 1, "one click lands one hit")
assert(PickaxeClip.PATTERN_CONTACT_FRAMES[1] == 7 and PickaxeClip.PATTERN_CONTACT_FRAMES[2] == 7
    and PickaxeClip.PATTERN_CONTACT_FRAMES[3] == 7, "contact frame 7 on every swing")
assert(state.activeStage == 0 and state.nextStage == 2, "one hit ended, next click is stage 2")

-- The locked visual pose values at the contact row are unchanged.
local contact = PickaxeClip.sampleStrikeR6(1, 7 / 30)
assert(near(contact.pitch, -30) and near(contact.roll, -40), "contact shoulder pitch -30, roll -40")
assert(near(contact.twist, 30) and near(contact.rootPitch, 8), "contact twist +30, root pitch cap 8")
assert(near(contact.elbow, -45) and near(contact.wrist, 10), "contact elbow -45, wrist +10")
local chamber = PickaxeClip.sampleStrikeR6(1, 4 / 30)
local follow = PickaxeClip.sampleStrikeR6(1, 12 / 30)
assert(near(chamber.pitch, 60) and near(follow.pitch, -30), "chamber +60, follow -30")

print("FORGE_HIT_OK power=true noPower=true range=true oneHit=true contact=7")
'''


class ForgeHitLuauTest(unittest.TestCase):
    def test_forge_hit_gate_runs_in_luau(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        header = (
            "local Enum = { AnimationPriority = { Action2 = 0 } }\n"
            "if not math.clamp then\n"
            "\tmath.clamp = function(x, lo, hi) return math.max(lo, math.min(hi, x)) end\n"
            "end\n"
        )
        clip = text(CLIP).replace("return PickaxeClip\n", "")
        hit = text(HIT).replace(
            'local PickaxeClip = require(script.Parent:WaitForChild("PickaxeClip"))', ""
        )
        spec = (
            header
            + "local PickaxeClip = (function()\n" + clip + "\n\treturn PickaxeClip\nend)()\n"
            + "local PickaxeHit = (function()\n" + hit + "\nend)()\n"
            + LUAU_SPEC
        )
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "forge_hit.spec.luau"
            path.write_text(spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder,
                                 capture_output=True, text=True, timeout=30)
        out = (run.stdout + run.stderr).strip()
        self.assertEqual(0, run.returncode, out)
        self.assertIn("FORGE_HIT_OK power=true noPower=true range=true oneHit=true contact=7", out)


class ForgeHitSourceTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.hit = code_only(text(HIT))
        cls.mining = code_only(text(MINING))
        cls.swing = code_only(text(SWING))
        cls.client = code_only(text(MINECLIENT))
        cls.clip = code_only(text(CLIP))
        cls.pickaxe = code_only(text(PICKAXE))

    def test_server_hit_reuses_the_power_gate_and_reach_rule(self) -> None:
        self.assertIn('WaitForChild("PickaxeHit")', self.mining)
        self.assertIn("local REACH = PickaxeHit.REACH", self.mining)
        self.assertIn("PickaxeHit.inRange(d, facing, REACH) and facing > bestScore", self.mining)
        self.assertIn("if not PickaxeHit.powerMeets(tierPick, need) then", self.mining)
        # Refusal text and the existing pick-level source are unchanged.
        self.assertIn('local line = string.format("This seam needs a %s.", Config.picks[need] or "better pick")', self.mining)
        self.assertIn('local rawNeed = seam:GetAttribute("Pick")', self.mining)
        self.assertIn('local need = tonumber(rawNeed) or 1', self.mining)
        self.assertIn("local tierPick = math.max(1, math.floor(pick))", self.mining)
        # No new stat or balance number is added by the hit module.
        self.assertIn("PickaxeHit.REACH = 13", self.hit)
        self.assertIn("PickaxeHit.FACING_MIN = 0.1", self.hit)
        self.assertNotIn("Mining Power", self.hit)

    def test_hit_is_separate_from_the_visual_pick_head_position(self) -> None:
        # The server strike and seam finder never read a pick head position or head part.
        for forbidden in ("HG_Head", "headEnd", "pickHead", "PickHead", "HeadContact"):
            self.assertNotIn(forbidden, self.mining, forbidden + " must not drive the hit")
        nearest = self.mining[self.mining.index("local function nearestSeam"):self.mining.index("local function refuse")]
        self.assertIn("local eye = root.Position", nearest)
        self.assertNotIn("Handle", nearest)
        strike = self.mining[self.mining.index("function PhysicalMining.strike"):]
        self.assertNotIn("handle", strike.lower())
        self.assertNotIn("Right Arm", strike)
        # The swing pose is sampled in PickaxeSwing, and the hit fires on the contact callback.
        self.assertIn("local pose = PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", self.swing)
        self.assertIn("if state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) - PickaxeSwing.CLOCK_EPS and not state.fired then", self.swing)
        self.assertIn("if state.fired then", self.swing)
        self.assertIn('character:SetAttribute("HG_ImpactFrame", contactFrame)', self.swing)

    def test_one_hit_per_click_and_contact_frame_seven_on_the_client(self) -> None:
        self.assertIn("local action, stage = PickaxeClip.patternTap(pattern)", self.client)
        self.assertIn("startStrike(stage)", self.client)
        self.assertIn("local sent = false", self.client)
        self.assertIn("if sent then", self.client)
        self.assertIn("sent = true", self.client)
        self.assertIn("swingArm(function()", self.client)
        self.assertLess(self.client.index("swingArm(function()"), self.client.index("ev:FireServer(aim)"))
        self.assertIn("PickaxeClip.PATTERN_SWING_FRAMES = 20", self.clip)
        self.assertIn("PickaxeClip.CONTACT_FRAME = 7", self.clip)
        self.assertIn("PickaxeClip.CONTACT_TIME = 7 / 30", self.clip)
        self.assertIn("PickaxeClip.PATTERN_CONTACT_FRAMES = { 7, 7, 7 }", self.clip)
        self.assertIn("PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }", self.clip)

    def test_locked_pose_and_grip_values_are_unchanged(self) -> None:
        for row in (
            "strikeKey(4, 60, 0, -45, 0)",
            "strikeKey(7, -30, -40, -45, 30)",
            "strikeKey(12, -30, 0, -65, 30)",
        ):
            self.assertIn(row, self.clip)
        self.assertIn("PickaxeClip.ROOT_CAP_DEG = 8", self.clip)
        self.assertIn("PickaxeClip.PITCH_CAP_DEG = 95", self.clip)
        self.assertIn("Pickaxe.GRIP_LEAN_OUT_DEG = 0", self.pickaxe)
        self.assertIn("Pickaxe.GRIP_LEAN_FORWARD_DEG = 45", self.pickaxe)
        # No rig change: BlockyBody and the joint list stay untouched by this pass.
        self.assertNotIn("AnimationConstraint", self.hit)
        self.assertNotIn("BlockyBody", self.hit)


if __name__ == "__main__":
    unittest.main()
