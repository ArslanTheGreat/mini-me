"""Pickaxe feel pass 9: heavier three-swing timing and direction-matched slash arcs (TEST ONLY).

Pins the new contact hold, settle key and arc direction numbers. Runs the real
`Shared/PickaxeClip` sampler with the repo Luau binary when present. No Studio Play frame.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MAP = ROOT / "projects" / "hidden-gems"
CLIP = SRC / "shared" / "PickaxeClip.luau"
SWING = SRC / "shared" / "PickaxeSwing.luau"
JUICE = SRC / "shared" / "PickaxeJuice.luau"
CLIENT = SRC / "client" / "PickaxeJuiceClient.luau"


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


class PickaxeFeelWeightTest(unittest.TestCase):
    def setUp(self) -> None:
        self.clip_raw = CLIP.read_text(encoding="utf-8")
        self.clip = code_only(self.clip_raw)
        self.swing = code_only(SWING.read_text(encoding="utf-8"))
        self.juice = code_only(JUICE.read_text(encoding="utf-8"))
        self.client = code_only(CLIENT.read_text(encoding="utf-8"))

    def test_timing_numbers_are_pinned(self) -> None:
        for line in (
            "PickaxeClip.FPS = 30",
            "PickaxeClip.LENGTH_FRAMES = 20",
            "PickaxeClip.CONTACT_FRAME = 7",
            "PickaxeClip.CONTACT_TIME = 7 / 30",
            "PickaxeClip.FOLLOW_FRAME = 12",
            "PickaxeClip.FOLLOW_TIME = 12 / 30",
            "PickaxeClip.CONTACT_HOLD_FRAMES = 2",
            "PickaxeClip.HOLD_FRAME = 9",
            "PickaxeClip.SETTLE_FRAME = 15",
            "PickaxeClip.PATTERN_HOLD_FRAMES = { 2, 2, 2 }",
            "PickaxeClip.PATTERN_TOTAL_FRAMES = 20",
            "PickaxeClip.PATTERN_TOTAL_SECONDS = 20 / 30",
            "PickaxeClip.PATTERN_CONTACT_FRAMES = { 7, 7, 7 }",
            "PickaxeClip.PATTERN_FOLLOW_FRAMES = { 12, 12, 12 }",
            "PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }",
        ):
            self.assertIn(line, self.clip)
        self.assertEqual(3, self.clip.count("holdFrames = PickaxeClip.CONTACT_HOLD_FRAMES"))
        self.assertEqual(3, self.clip.count("holdFrame = PickaxeClip.HOLD_FRAME"))
        self.assertEqual(3, self.clip.count("settleFrame = PickaxeClip.SETTLE_FRAME"))

    def test_hold_and_settle_keys_are_pinned(self) -> None:
        for row in (
            "strikeKey(7, -30, -40, -45, 30)",
            "strikeKey(9, -30, -40, -45, 30)",
            "strikeKey(12, -30, 0, -65, 30)",
            "strikeKey(15, -18, 0, -35, 18)",
            "strikeKey(7, -30, 55, -45, 30)",
            "strikeKey(9, -30, 55, -45, 30)",
            "strikeKey(12, -30, 30, -65, 30)",
            "strikeKey(15, -18, 18, -35, 18)",
            "strikeKey(7, -30, -55, -45, 30)",
            "strikeKey(9, -30, -55, -45, 30)",
            "strikeKey(12, -30, -30, -65, 30)",
            "strikeKey(15, -18, -18, -35, 18)",
            "strikeKey(20, 0, 0, 0, 0)",
        ):
            self.assertIn(row, self.clip)
        self.assertIn("[9] = 10", self.clip)
        self.assertIn("[15] = 8", self.clip)

    def test_real_sampler_holds_contact_then_settles(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary in this environment")
        body = re.sub(r"\nreturn PickaxeClip\s*$", "", self.clip_raw.rstrip())
        header = (
            "local Enum = { AnimationPriority = { Action2 = 0 } }\n"
            "if not math.clamp then\n"
            "\tmath.clamp = function(x, lo, hi) return math.max(lo, math.min(hi, x)) end\n"
            "end\n"
        )
        spec = header + body + "\n" + r'''
local function near(a, b)
	return math.abs(a - b) < 1e-6
end
for stage = 1, 3 do
	local c = PickaxeClip.sampleStrikeR6(stage, 7 / 30)
	local h8 = PickaxeClip.sampleStrikeR6(stage, 8 / 30)
	local h9 = PickaxeClip.sampleStrikeR6(stage, 9 / 30)
	local m10 = PickaxeClip.sampleStrikeR6(stage, 10 / 30)
	local f12 = PickaxeClip.sampleStrikeR6(stage, 12 / 30)
	local s15 = PickaxeClip.sampleStrikeR6(stage, 15 / 30)
	local r20 = PickaxeClip.sampleStrikeR6(stage, 20 / 30)
	assert(near(c.frame, 7) and near(h8.frame, 8) and near(h9.frame, 9), "hold frames")
	for _, field in ipairs({ "pitch", "roll", "elbow", "waist", "wrist", "rootPitch", "twist" }) do
		assert(near(c[field], h8[field]), "frame 8 holds contact " .. field)
		assert(near(c[field], h9[field]), "frame 9 holds contact " .. field)
	end
	assert(not near(m10.pitch, h9.pitch) or not near(m10.roll, h9.roll), "frame 10 moves after hold")
	assert(near(f12.frame, 12), "follow frame 12")
	assert(near(s15.frame, 15), "settle frame 15")
	assert(near(r20.pitch, 0) and near(r20.roll, 0) and near(r20.elbow, 0) and near(r20.waist, 0), "rest at 20")
end
local d = PickaxeClip.sampleStrikeR6(1, 7 / 30)
local l = PickaxeClip.sampleStrikeR6(2, 7 / 30)
local r = PickaxeClip.sampleStrikeR6(3, 7 / 30)
assert(near(d.pitch, -30) and near(d.roll, -40), "down contact kept")
assert(near(l.roll, 55) and near(r.roll, -55), "diagonal contacts kept")
assert(PickaxeClip.PATTERN_HOLD_FRAMES[1] == 2 and PickaxeClip.PATTERN_HOLD_FRAMES[2] == 2
	and PickaxeClip.PATTERN_HOLD_FRAMES[3] == 2, "hold list")
print("WEIGHT OK")
'''
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "weight.spec.luau"
            path.write_text(spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        out = (run.stdout + run.stderr).strip()
        self.assertEqual(0, run.returncode, out)
        self.assertIn("WEIGHT OK", out)

    def test_slash_arc_direction_is_pinned(self) -> None:
        for line in (
            "PickaxeJuice.ARC_DIRECTION = {",
            '{ key = "down", tilt = 0, side = 0, lift = 0, span = 1.0 },',
            '{ key = "left", tilt = -14, side = -0.28, lift = 0.06, span = 1.0 },',
            '{ key = "right", tilt = 14, side = 0.28, lift = 0.06, span = 1.0 },',
            "function PickaxeJuice.arcDirection(stage): any",
            "n = math.clamp(math.floor(n), 1, #PickaxeJuice.ARC_DIRECTION)",
            "return PickaxeJuice.ARC_DIRECTION[n]",
        ):
            self.assertIn(line, self.juice)
        for line in (
            "local arc = Juice.arcDirection(stage)",
            "local arcSide = finiteNumber(arc and arc.side, 0)",
            "local arcLift = finiteNumber(arc and arc.lift, 0)",
            "local arcTilt = finiteNumber(arc and arc.tilt, 0)",
            "local arcSpan = math.clamp(finiteNumber(arc and arc.span, 1), 0.7, 1.3)",
            "center = center + right * arcSide + Vector3.new(0, arcLift, 0)",
            "span = span * arcSpan",
            "tiltDeg = tiltDeg + arcTilt",
            "local seconds = tonumber(CONFIG.slashSeconds) or 1.0",
            "if player:GetAttribute(\"HG_CamShake\") ~= true then",
        ):
            self.assertIn(line, self.client)
        for line in (
            "slashSeconds = 1.0",
            "sparkCount = 12",
            "impactFrameSeconds = 0.06",
        ):
            self.assertIn(line, self.juice)

    def test_swing_still_uses_contact_and_start_blend(self) -> None:
        self.assertIn("PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", self.swing)
        self.assertIn("if state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) - PickaxeSwing.CLOCK_EPS and not state.fired then", self.swing)
        self.assertIn("if state.elapsed >= PickaxeClip.LENGTH - PickaxeSwing.CLOCK_EPS then", self.swing)
        self.assertIn("if current.startC0 and current.elapsed < 0.1 then", self.swing)
        self.assertIn("live.C0 = current.startC0:Lerp(targetC0, math.clamp(current.elapsed / 0.1, 0, 1))", self.swing)

    def test_beta_and_map_copies_match(self) -> None:
        self.assertEqual(CLIP.read_bytes(), (MAP / "Shared" / "PickaxeClip.luau").read_bytes())
        self.assertEqual(JUICE.read_bytes(), (MAP / "Shared" / "PickaxeJuice.luau").read_bytes())
        self.assertEqual(CLIENT.read_bytes(), (MAP / "Client" / "PickaxeJuiceClient.luau").read_bytes())


if __name__ == "__main__":
    unittest.main()
