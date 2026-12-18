"""Item 4: the one-hit-per-click pickaxe three-swing pattern.

One click plays one full swing on the R6 right arm (raise, contact on frame 7, back to rest) and never
chains into a second hit. Clicks repeat straight down, left diagonal, right diagonal, then straight down
again; the pattern resets after the third click, after about 1 s with no click, and on respawn or re-equip.

Reads and runs the real `Shared/PickaxeClip` pattern data and state machine with the luau
binary when present, then guards the `PickaxeSwing` contact-frame proof and the
`MineLifeClient` input rule.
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
CLIP = SRC / "shared" / "PickaxeClip.luau"
SWING = SRC / "shared" / "PickaxeSwing.luau"
MINECLIENT = SRC / "client" / "MineLifeClient.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


LUAU_SPEC = r'''
assert(#PickaxeClip.STRIKES == 3, "three pattern swings")
assert(PickaxeClip.PATTERN_COUNT == 3)
assert(PickaxeClip.FPS == 30)
assert(PickaxeClip.PATTERN_SWING_FRAMES == 20)
assert(PickaxeClip.PATTERN_TOTAL_FRAMES == 20)
assert(math.abs(PickaxeClip.PATTERN_TOTAL_SECONDS - 20 / 30) < 1e-9, "one swing is 20 frames")
assert(math.abs(PickaxeClip.PATTERN_RESET_SECONDS - 1.0) < 1e-9, "pause reset is 1.0 s")
assert(PickaxeClip.contactFramesText() == "7,7,7", "contact frames recorded")
assert(PickaxeClip.PATTERN_NEXT[1] == 2 and PickaxeClip.PATTERN_NEXT[2] == 3 and PickaxeClip.PATTERN_NEXT[3] == 1,
	"clicks repeat 1 -> 2 -> 3 -> 1")

local ids = { "down", "left", "right" }
local names = { "straight down", "left diagonal", "right diagonal" }
local follows = { 12, 12, 12 }

for i, row in ipairs(PickaxeClip.STRIKES) do
	assert(row.stage == i, "stage order")
	assert(row.id == ids[i], "swing id " .. tostring(row.id))
	assert(row.name == names[i], "swing name " .. tostring(row.name))
	assert(row.frames == 20, "twenty frames each")
	assert(row.holdFrames == 2, "two-frame contact hold")
	assert(row.totalFrames == 20, "each click is one 20-frame swing")
	assert(row.frames == row.totalFrames, "swing frames add up")
	assert(row.contactFrame == 7, "contact frame")
	assert(math.abs(row.contactTime - 7 / 30) < 1e-9, "contact time")
	assert(row.followFrame == follows[i], "follow frame")
	assert(PickaxeClip.PATTERN_HOLD_FRAMES[i] == 2)
	assert(PickaxeClip.PATTERN_CONTACT_FRAMES[i] == 7)
	assert(PickaxeClip.PATTERN_FOLLOW_FRAMES[i] == 12)
	assert(#row.keys == 7, "seven keys per swing")
	assert(row.keys[1].frame == 0)
	assert(row.keys[2].frame == 4, "chamber at frame 4")
	assert(row.keys[3].frame == 7, "contact key at frame 7")
	assert(row.keys[4].frame == 9, "hold key at frame 9")
	assert(row.keys[5].frame == row.followFrame, "follow key")
	assert(row.keys[6].frame == 15, "settle key at frame 15")
	assert(row.keys[7].frame == 20, "recover at frame 20")
	for _, endKey in ipairs({ row.keys[1], row.keys[7] }) do
		assert(endKey.RightShoulder == 0 and endKey.RightShoulderRoll == 0
			and endKey.RightElbow == 0 and endKey.Waist == 0, "neutral at start/end")
	end
end

-- The three swings read as different motions with the same weight and timing:
-- straight down is a forward pitch chop with no roll; left and right add opposite rolls.
local d = PickaxeClip.sampleStrikeR6(1, 7 / 30)
local l = PickaxeClip.sampleStrikeR6(2, 7 / 30)
local r = PickaxeClip.sampleStrikeR6(3, 7 / 30)
assert(math.abs(d.frame - 7) < 1e-9 and math.abs(l.frame - 7) < 1e-9 and math.abs(r.frame - 7) < 1e-9)
assert(math.abs(d.pitch - (-30)) < 1e-9 and math.abs(d.roll - (-40)) < 1e-9, "straight down is the clip 8860 contact: shoulder pitch -30, roll -40")
assert(math.abs(l.pitch - d.pitch) < 1e-9 and math.abs(r.pitch - d.pitch) < 1e-9, "same pitch on all three")
assert(l.roll > 40 and r.roll < -40, "positive roll is character left; left diagonal +, right diagonal -")
assert(math.abs(l.roll + r.roll) < 1e-9, "the two diagonals roll the same amount, opposite sides")
assert(math.abs(l.roll) >= 50 and math.abs(r.roll) >= 50, "diagonal rolls read clearly")
assert(d.roll ~= l.roll and l.roll ~= r.roll and d.roll ~= r.roll, "three distinct contact angles")
assert(d.rootPitch <= 8 and l.rootPitch <= 8 and r.rootPitch <= 8, "root cap stays 8")

-- ---- state machine at 30 fps: ONE click gives ONE hit, in the repeating 3-swing pattern ----
local dt = 1 / 30
local state = PickaxeClip.newPattern()
assert(state.nextStage == 1 and state.activeStage == 0 and state.elapsed == 0 and state.idle == 0
	and state.lastAction == "idle", "new pattern is idle at straight down")

local function playOneClick(patternState, label)
	local before = patternState.loops or 0
	local tapAction, tapStage = PickaxeClip.patternTap(patternState)
	assert(tapAction == "start", label .. ": tap starts one swing, got " .. tostring(tapAction))
	local sawEnd = 0
	for frame = 1, 20 do
		local stepAction, stepStage, fromStage = PickaxeClip.patternStep(patternState, dt)
		if stepAction == "end" then
			assert(frame == 20, label .. ": one click plays one 20-frame swing, ended on frame " .. tostring(frame))
			assert(fromStage == tapStage and stepStage == 0, label .. ": end clears the active stage")
			sawEnd += 1
		else
			assert(stepAction == "run", label .. ": unexpected step " .. tostring(stepAction))
			assert(stepStage == tapStage, label .. ": no second hit inside one click")
		end
	end
	assert(sawEnd == 1, label .. ": exactly one hit per click")
	assert(patternState.activeStage == 0 and patternState.elapsed == 0, label .. ": swing rests after 20 frames")
	assert((patternState.loops or 0) == before + 1, label .. ": one complete swing counted")
	return tapStage
end

-- Extra tap during the visible swing is ignored and never chains a second hit.
local firstAction, firstStage = PickaxeClip.patternTap(state)
assert(firstAction == "start" and firstStage == 1, "click 1 is straight down")
local busyAction, busyStage = PickaxeClip.patternTap(state)
assert(busyAction == "ignore" and busyStage == 1, "a second tap during the swing cannot chain a hit")
for frame = 1, 20 do
	local stepAction = PickaxeClip.patternStep(state, dt)
	if frame < 20 then
		assert(stepAction == "run", "one click stays on one swing until frame 20")
	else
		assert(stepAction == "end", "one click ends at frame 20")
	end
end
assert(state.activeStage == 0 and state.loops == 1, "click 1 finished one hit")
assert(state.nextStage == 2, "after click 1 the next click is stage 2")

-- Clicks 2, 3 and 4 give left diagonal, right diagonal, then straight down again.
assert(playOneClick(state, "click 2") == 2, "click 2 is left diagonal")
assert(state.nextStage == 3, "after click 2 the next click is stage 3")
assert(playOneClick(state, "click 3") == 3, "click 3 is right diagonal")
assert(state.nextStage == 1, "after click 3 (right diagonal) the pattern resets to straight down")
assert(playOneClick(state, "click 4") == 1, "click 4 is straight down again")

-- A pause of about 1 second with no click resets the pattern to straight down.
local pauseTap, pauseStage = PickaxeClip.patternTap(state)
assert(pauseTap == "start" and pauseStage == 2, "pause setup: click 2 is left diagonal")
for _ = 1, 20 do PickaxeClip.patternStep(state, dt) end
assert(state.activeStage == 0 and state.nextStage == 3, "next click would be right diagonal before the pause")
local resetAt = 0
for frame = 1, 30 do
	local action = PickaxeClip.patternStep(state, dt)
	if action == "reset" then
		resetAt = frame
		break
	end
end
assert(resetAt == 10, "pattern resets 1.0 s after the click (10 frames after the 20-frame swing), got " .. tostring(resetAt))
assert(state.nextStage == 1 and state.resets == 1, "pause reset returns the pattern to straight down")
local afterPauseAction, afterPauseStage = PickaxeClip.patternTap(state)
assert(afterPauseAction == "start" and afterPauseStage == 1, "click after the pause is straight down")
for _ = 1, 20 do PickaxeClip.patternStep(state, dt) end

-- A respawn or re-equip resets the pattern to straight down.
PickaxeClip.patternReset(state)
assert(state.nextStage == 1 and state.activeStage == 0 and state.elapsed == 0 and state.idle == 0
	and state.loops == 0 and state.resets == 0 and state.lastAction == "reset", "pattern reset is idle at straight down")
assert(playOneClick(state, "after respawn") == 1, "after respawn click 1 is straight down")
assert(playOneClick(state, "click 2 after respawn") == 2, "click 2 after respawn is left diagonal")
assert(state.nextStage == 3, "next click would be right diagonal before re-equip")
local requipAction, requipStage = PickaxeClip.patternTap(state)
assert(requipAction == "start" and requipStage == 3 and state.activeStage == 3, "click 3 starts right diagonal")
PickaxeClip.patternStep(state, dt)
PickaxeClip.patternReset(state)
assert(state.activeStage == 0 and state.nextStage == 1 and state.elapsed == 0,
	"re-equip reset clears a swing in progress and returns to straight down")
assert(playOneClick(state, "after re-equip") == 1, "after re-equip click 1 is straight down")
assert(PickaxeClip.PATTERN_COUNT == 3 and #PickaxeClip.STRIKES == 3, "three swing types")

print(string.format("PATTERN OK swings=%d frames=%d seconds=%.4f contacts=%s reset=%.1f order=1->2->3->1 loops=%d",
	PickaxeClip.PATTERN_COUNT, PickaxeClip.PATTERN_TOTAL_FRAMES, PickaxeClip.PATTERN_TOTAL_SECONDS,
	PickaxeClip.contactFramesText(), PickaxeClip.PATTERN_RESET_SECONDS, state.loops))
'''


class PickaxePatternTest(unittest.TestCase):
    def setUp(self) -> None:
        self.clip_raw = CLIP.read_text(encoding="utf-8")
        self.clip = strip_comments(self.clip_raw)
        self.swing_raw = SWING.read_text(encoding="utf-8")
        self.swing = strip_comments(self.swing_raw)
        self.mine_raw = MINECLIENT.read_text(encoding="utf-8")
        self.mine = strip_comments(self.mine_raw)

    def test_pattern_frame_table_and_state_machine_run_in_luau(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        body = re.sub(r"\nreturn PickaxeClip\s*$", "", self.clip_raw.rstrip())
        header = (
            "local Enum = { AnimationPriority = { Action2 = 0 } }\n"
            "if not math.clamp then\n"
            "\tmath.clamp = function(x, lo, hi) return math.max(lo, math.min(hi, x)) end\n"
            "end\n"
        )
        spec = header + body + "\n" + LUAU_SPEC
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "pattern.spec.luau"
            path.write_text(spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        out = (run.stdout + run.stderr).strip()
        self.assertEqual(0, run.returncode, out)
        self.assertIn(
            "PATTERN OK swings=3 frames=20 seconds=0.6667 contacts=7,7,7 reset=1.0 order=1->2->3->1 loops=1",
            out,
        )

    def test_the_frame_table_is_recorded_in_the_shared_clip(self) -> None:
        for line in (
            "PickaxeClip.PATTERN_COUNT = 3",
            "PickaxeClip.PATTERN_SWING_FRAMES = 20",
            "PickaxeClip.PATTERN_HOLD_FRAMES = { 2, 2, 2 }",
            "PickaxeClip.PATTERN_TOTAL_FRAMES = 20",
            "PickaxeClip.PATTERN_TOTAL_SECONDS = 20 / 30",
            "PickaxeClip.PATTERN_CONTACT_FRAMES = { 7, 7, 7 }",
            "PickaxeClip.PATTERN_FOLLOW_FRAMES = { 12, 12, 12 }",
            "PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }",
            "PickaxeClip.PATTERN_RESET_SECONDS = 1.0",
        ):
            self.assertIn(line, self.clip)
        for name in ('name = "straight down"', 'name = "left diagonal"', 'name = "right diagonal"'):
            self.assertIn(name, self.clip)
        # The old one-click chain is gone.
        self.assertNotIn("3-hit", self.clip)
        self.assertNotIn("COMBO_", self.clip)
        self.assertNotIn("one click chains", self.clip)
        # The base clip still has its exact five key rows and contact on frame 7.
        frames = [int(f) for f in re.findall(r"\{ frame = (\d+)", self.clip_raw)]
        self.assertEqual(frames, [0, 4, 7, 12, 20])

    def test_the_swing_reads_the_stage_and_records_the_contact_frame(self) -> None:
        swing = self.swing
        self.assertIn('character:GetAttribute("HG_ComboStage")', swing)
        self.assertIn("math.clamp(math.floor(requestedStage), 1, PickaxeClip.PATTERN_COUNT)", swing)
        self.assertIn("PickaxeClip.sampleStrikeR6(state.swingStage or 1, state.elapsed)", swing)
        self.assertNotIn("PickaxeClip.sampleR6(state.elapsed)", swing)
        self.assertIn("PickaxeClip.contactFramesText()", swing)
        self.assertIn('character:SetAttribute("HG_ContactFrame", strike.contactFrame)', swing)
        self.assertIn('character:SetAttribute("HG_ContactFrames", PickaxeClip.contactFramesText())', swing)
        self.assertIn('character:SetAttribute("HG_ComboStage", stage)', swing)
        self.assertIn('character:SetAttribute("HG_ComboName", strike.name)', swing)
        self.assertIn('character:SetAttribute("HG_SwingStage", stage)', swing)
        self.assertIn('character:SetAttribute("HG_SwingId", strike.id)', swing)
        self.assertIn('character:SetAttribute("HG_ImpactFrame", contactFrame)', swing)
        self.assertIn('character:SetAttribute("HG_ImpactStage", stage)', swing)
        self.assertIn('character:SetAttribute("HG_ImpactName", swingName)', swing)
        self.assertIn('character:SetAttribute("HG_ContactWall", contactWall)', swing)
        self.assertIn('character:SetAttribute("HG_SwingStartWall", startedWall)', swing)
        # The blow fires on the swing's own contact time, once, from the PreSimulation clock.
        self.assertIn("if state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) - PickaxeSwing.CLOCK_EPS and not state.fired then", swing)
        self.assertIn("if state.fired then", swing)
        self.assertIn("fireImpact(character, state)", swing)
        self.assertIn("if state.elapsed >= PickaxeClip.LENGTH - PickaxeSwing.CLOCK_EPS then", swing)
        self.assertNotIn("nextStage", swing, "PickaxeSwing plays one click and never chains")
        self.assertEqual(swing.count("RunService.PreSimulation:Connect"), 1)
        self.assertNotIn("RunService.RenderStepped:Connect", swing)
        # No new camera shake: the opt-in /shake gate is the only camera offset path.
        self.assertIn('player:GetAttribute("HG_CamShake") == true', swing)
        self.assertIn("if shakeOn(character) then\n\t\tcamShake(character)", swing)

    def test_damage_and_dig_wait_for_the_contact_callback_not_the_tap(self) -> None:
        mine = self.mine
        self.assertIn("PickaxeClip.newPattern()", mine)
        self.assertIn("PickaxeClip.patternTap(pattern)", mine)
        self.assertIn("PickaxeClip.patternStep(pattern, dt)", mine)
        self.assertIn("PickaxeClip.strike(stage)", mine)
        self.assertIn('target:SetAttribute("HG_ContactFrames", PickaxeClip.contactFramesText())', mine)
        self.assertIn('target:SetAttribute("HG_ContactFrame", row.contactFrame)', mine)
        self.assertIn('target:SetAttribute("HG_ContactTime", row.contactTime)', mine)
        self.assertIn('target:SetAttribute("HG_ComboHold", row.holdFrames)', mine)
        self.assertIn('target:SetAttribute("HG_ComboStageFrames", row.totalFrames)', mine)
        self.assertIn('target:SetAttribute("HG_ComboTotalFrames", PickaxeClip.PATTERN_TOTAL_FRAMES)', mine)
        self.assertIn('target:SetAttribute("HG_ComboTotalSeconds", PickaxeClip.PATTERN_TOTAL_SECONDS)', mine)
        self.assertIn('target:SetAttribute("HG_PatternNextStage", pattern.nextStage or 1)', mine)
        self.assertIn('target:SetAttribute("HG_PatternResetSeconds", PickaxeClip.PATTERN_RESET_SECONDS)', mine)
        # One tap path: the old fixed 0.4 s gate is gone; the action and tool hooks still call swing().
        for gone in ("canSwing", "TOOL_GAP", "lastSwingAt", "hasPickaxe", "TOOL_TRAIL", "SwingTrail", "HG_TrailPool"):
            self.assertNotIn(gone, mine)
        self.assertIn('ContextActionService:BindAction("HG_Swing"', mine)
        self.assertIn("asTool.Activated:Connect", mine)
        self.assertIn('if tool:GetAttribute("ToolId") == "pickaxe" then\n\t\t\tswing()', mine)
        self.assertIn("local function swing()", mine)
        self.assertIn("local action, stage = PickaxeClip.patternTap(pattern)", mine)
        self.assertIn("startStrike(stage)", mine)
        # The pattern clock must exist before startStrike calls it, or the first tap throws and never swings.
        forward_at = mine.index("local startPatternLoop, stopPatternLoop")
        strike_at = mine.index("local function startStrike(stage: number)")
        self.assertLess(forward_at, strike_at, "startStrike still calls pattern functions declared after it")
        start_block = mine[strike_at:mine.index("local function swing()", strike_at)]
        self.assertIn("startPatternLoop()", start_block)
        self.assertIn('publishPattern(stage, "active", false)', start_block)
        self.assertIn("swingArm(function()", start_block)
        self.assertIn("stopPatternLoop = function()", mine)
        self.assertIn("startPatternLoop = function()", mine)
        self.assertIn("patternConn = RunService.Heartbeat:Connect(patternBeat)", mine)
        # The R6 arm plays on every click with no pickaxe/R6-attribute gate that can be false on the swapped body.
        self.assertIn('PickaxeSwing.play(ch, "swing", onImpact)', mine)
        swing = self.swing
        self.assertIn('character:GetAttribute("HG_ComboStage")', swing)
        self.assertIn("return PickaxeSwing.playR6(character, kind, onImpact)", swing)
        for gate in ("HG_BodyRig", "HumanoidRigType", "Enum.HumanoidRigType.R15"):
            self.assertNotIn(gate, swing, "the R6 swing must not gate on " + gate)
        # The remote is sent in the swingArm impact callback, not on the tap.
        fire_at = mine.index("ev:FireServer(aim)")
        arm_at = mine.index("swingArm(function()")
        self.assertLess(arm_at, fire_at)
        self.assertNotIn("ev:FireServer(aim)\n\ttask.delay", mine)
        # No movement speeds, wind, stamina or HUD files are touched here.
        for forbidden in ("WalkSpeed", "SprintStamina", "SprintWind", "SprintBar", "CameraOffset"):
            self.assertNotIn(forbidden, mine)

    def test_the_contact_frames_and_pattern_are_reported_in_the_client_log(self) -> None:
        mine = self.mine
        self.assertIn('print("[Swing] pattern: " .. PickaxeClip.describePattern())', mine)
        self.assertIn(
            'print(string.format("[Swing] click %d/%d %s (%s): %d frames at %d fps, contact frame %d at %.4f s (one hit)",',
            mine,
        )
        self.assertIn(
            'print(string.format("[Swing] tap during swing stage %d: ignored; one click plays one hit", stage))',
            mine,
        )
        self.assertIn(
            'print(string.format("[Swing] click %d/%d ended: one hit complete, next click is stage %d",',
            mine,
        )
        self.assertIn('print("[Swing] pattern reset to straight down after a pause")', mine)
        for gone in ("describeCombo", "3-hit combo", "auto-chaining", "strikes 1 to 3", "stage 1 -> 2 -> 3"):
            self.assertNotIn(gone, mine)

    def test_one_click_is_one_hit_and_pattern_resets_on_pause_respawn_and_reequip(self) -> None:
        clip = self.clip
        mine = self.mine
        # The state machine owns the pattern: no chain, no buffered tap and no slow reset.
        self.assertIn("function PickaxeClip.newPattern()", clip)
        self.assertIn("function PickaxeClip.patternReset(state)", clip)
        self.assertIn("function PickaxeClip.patternTap(state)", clip)
        self.assertIn("function PickaxeClip.patternStep(state, dt: number)", clip)
        self.assertIn("PickaxeClip.PATTERN_NEXT = { 2, 3, 1 }", clip)
        self.assertIn("PickaxeClip.PATTERN_RESET_SECONDS = 1.0", clip)
        self.assertIn("state.nextStage = PickaxeClip.nextStage(stage)", clip)
        self.assertNotIn('return "advance"', clip)
        self.assertNotIn('return "buffer"', clip)
        self.assertNotIn("state.buffered = true", clip)
        # Respawn resets the pattern and re-hooks the tool; re-equip resets the pattern too.
        added = mine[mine.index("player.CharacterAdded:Connect(function(char)"):mine.index('return "MineLifeClient ready"')]
        self.assertIn("PickaxeClip.patternReset(pattern)\n\tstopPatternLoop()\n\tpublishPattern(0, \"idle\", false)", added)
        self.assertIn("if player.Character ~= char then\n\t\treturn\n\tend\n\twatchTools()", added)
        self.assertIn("asTool.Equipped:Connect", mine)
        self.assertIn("asTool.Unequipped:Connect", mine)
        equip = mine[mine.index("asTool.Equipped:Connect(function()"):mine.index("asTool.Unequipped:Connect(function()")]
        self.assertIn("PickaxeClip.patternReset(pattern)", equip)
        unequip = mine[mine.index("asTool.Unequipped:Connect(function()"):mine.index('print(string.format("[Swing] tool hooked')]
        self.assertIn("PickaxeClip.patternReset(pattern)", unequip)
        self.assertIn('if tool:GetAttribute("ToolId") == "pickaxe" then\n\t\t\tswing()', mine)
        # The beat only ends one click and resets the pause; it never starts a second strike.
        beat = mine[mine.index("local function patternBeat(dt)"):mine.index("startPatternLoop = function()")]
        self.assertNotIn("startStrike", beat)
        self.assertIn('if action == "end" then', beat)
        self.assertIn('elseif action == "reset" then', beat)
        self.assertIn('publishPattern(0, "idle", false)', beat)
        self.assertIn("if pattern.activeStage == 0 and pattern.nextStage == 1 then", beat)
        self.assertIn('PickaxeSwing.play(ch, "swing", onImpact)', mine)


if __name__ == "__main__":
    unittest.main()
