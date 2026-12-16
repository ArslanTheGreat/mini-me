"""Item 4: the three-strike pickaxe combo.

Master's words: "three hits from three angles in a row, slower and heavier, then loop."

Reads and runs the real `Shared/PickaxeClip` combo data and state machine with the luau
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
assert(#PickaxeClip.STRIKES == 3, "three strikes")
assert(PickaxeClip.COMBO_STRIKE_COUNT == 3)
assert(PickaxeClip.FPS == 30)
assert(PickaxeClip.COMBO_STRIKE_FRAMES == 20)
assert(PickaxeClip.COMBO_TOTAL_FRAMES == 150)
assert(math.abs(PickaxeClip.COMBO_TOTAL_SECONDS - 5.0) < 1e-9, "full combo is 5.0 s")
assert(PickaxeClip.contactFramesText() == "7,7,7", "contact frames recorded")
assert(PickaxeClip.COMBO_LOOP[1] == 2 and PickaxeClip.COMBO_LOOP[2] == 3 and PickaxeClip.COMBO_LOOP[3] == 1)

local names = { "down-and-across", "wide roll", "short chop" }
local holds = { 28, 30, 32 }
local totals = { 48, 50, 52 }
local follows = { 12, 13, 14 }
local expectedStageFrames = { 48, 50, 52 }
local expectedContacts = { 7, 7, 7 }

for i, row in ipairs(PickaxeClip.STRIKES) do
	assert(row.stage == i, "stage order")
	assert(row.name == names[i], "strike name " .. tostring(row.name))
	assert(row.frames == 20, "twenty frames each")
	assert(row.holdFrames == holds[i], "hold " .. tostring(row.holdFrames))
	assert(row.totalFrames == totals[i], "stage total " .. tostring(row.totalFrames))
	assert(row.frames + row.holdFrames == row.totalFrames, "stage frames add up")
	assert(row.contactFrame == expectedContacts[i], "contact frame")
	assert(math.abs(row.contactTime - 7 / 30) < 1e-9, "contact time")
	assert(row.followFrame == follows[i], "follow frame")
	assert(PickaxeClip.COMBO_STAGE_FRAMES[i] == totals[i])
	assert(PickaxeClip.COMBO_CONTACT_FRAMES[i] == 7)
	assert(PickaxeClip.COMBO_FOLLOW_FRAMES[i] == follows[i])
	assert(#row.keys == 5, "five keys per strike")
	assert(row.keys[1].frame == 0)
	assert(row.keys[2].frame == 4, "chamber at frame 4")
	assert(row.keys[3].frame == 7, "contact key at frame 7")
	assert(row.keys[4].frame == row.followFrame, "follow key")
	assert(row.keys[5].frame == 20, "recover at frame 20")
	for _, endKey in ipairs({ row.keys[1], row.keys[5] }) do
		assert(endKey.RightShoulder == 0 and endKey.RightShoulderRoll == 0
			and endKey.RightElbow == 0 and endKey.Waist == 0, "neutral at start/end")
	end
end

assert(PickaxeClip.STRIKES[1].keys == PickaxeClip.KEYS, "strike 1 is the existing down-and-across clip")

-- The three contact poses are three different angles, and stage 2 is the wide roll,
-- stage 3 is the compact short chop, stage 1 is down and across.
local s1 = PickaxeClip.sampleStrikeR6(1, 7 / 30)
local s2 = PickaxeClip.sampleStrikeR6(2, 7 / 30)
local s3 = PickaxeClip.sampleStrikeR6(3, 7 / 30)
assert(math.abs(s1.frame - 7) < 1e-9 and math.abs(s2.frame - 7) < 1e-9 and math.abs(s3.frame - 7) < 1e-9)
assert(math.abs(s1.pitch - (-75)) < 1e-9 and math.abs(s1.roll - (-40)) < 1e-9, "strike 1 down-and-across")
assert(math.abs(s2.roll) > math.abs(s1.roll) and math.abs(s2.roll) >= 75, "strike 2 is the wide roll")
assert(math.abs(s3.roll) < 10 and math.abs(s3.pitch) < math.abs(s1.pitch), "strike 3 is the short compact chop")
assert(s1.roll ~= s2.roll and s2.roll ~= s3.roll and s1.pitch ~= s2.pitch and s2.pitch ~= s3.pitch,
	"three distinct contact angles")
assert(s1.rootPitch <= 8 and s2.rootPitch <= 8 and s3.rootPitch <= 8, "root cap stays 8")

-- The follow key gets later (12, 13, 14) and the hold gets longer (28, 30, 32), so the
-- combo gets slower and heavier down the chain.
assert(follows[1] - 7 < follows[2] - 7 and follows[2] - 7 < follows[3] - 7)
assert(holds[1] < holds[2] and holds[2] < holds[3])

-- ---- state machine at 30 fps ----
local dt = 1 / 30
local state = PickaxeClip.newCombo()
assert(state.stage == 0 and state.elapsed == 0 and state.buffered == false, "new combo is idle")

local action, stage = PickaxeClip.comboTap(state)
assert(action == "start" and stage == 1 and state.stage == 1, "one tap starts strike 1")

-- Too fast: a tap during the 20-frame stroke is ignored; no queue, no skip.
action, stage = PickaxeClip.comboTap(state)
assert(action == "ignore" and stage == 1 and state.buffered == false, "tap at 0 is too fast")
for _ = 1, 10 do
	local runAction = PickaxeClip.comboStep(state, dt)
	assert(runAction == "run" and state.stage == 1, "still in strike 1 stroke")
end
action, stage = PickaxeClip.comboTap(state)
assert(action == "ignore" and stage == 1 and state.buffered == false, "tap at frame 10 is too fast")
for _ = 1, 10 do
	assert(PickaxeClip.comboStep(state, dt) == "run")
end
assert(math.abs(state.elapsed - 20 / 30) < 1e-9, "stroke ended at frame 20")
assert(state.stage == 1, "holding at the end of strike 1")

-- Hold buffer: one tap buffers next stage; a duplicate tap is ignored.
action, stage = PickaxeClip.comboTap(state)
assert(action == "buffer" and stage == 1 and state.buffered == true, "tap during hold buffers")
action, stage = PickaxeClip.comboTap(state)
assert(action == "ignore" and stage == 1 and state.buffered == true, "duplicate buffered tap ignored")
local lastAction = "run"
for _ = 1, 28 do
	lastAction = PickaxeClip.comboStep(state, dt)
end
assert(lastAction == "advance", "hold of 28 frames ended and buffered stage 2 starts, got " .. tostring(lastAction))
assert(state.stage == 2 and state.buffered == false and state.elapsed == 0, "stage 2 starts at hold end")

-- Stage 2: same rule, hold of 30 frames.
for _ = 1, 20 do
	assert(PickaxeClip.comboStep(state, dt) == "run")
end
action, stage = PickaxeClip.comboTap(state)
assert(action == "buffer" and stage == 2 and state.buffered == true, "buffer stage 3 during stage 2 hold")
for _ = 1, 30 do
	lastAction = PickaxeClip.comboStep(state, dt)
end
assert(lastAction == "advance" and state.stage == 3 and state.elapsed == 0, "stage 3 starts after 50 frames")

-- Stage 3: hold of 32 frames, buffered next is stage 1 (loop 1 -> 2 -> 3 -> 1).
for _ = 1, 20 do
	assert(PickaxeClip.comboStep(state, dt) == "run")
end
action, stage = PickaxeClip.comboTap(state)
assert(action == "buffer" and stage == 3 and state.buffered == true, "buffer loop stage 1 during stage 3 hold")
for _ = 1, 32 do
	lastAction = PickaxeClip.comboStep(state, dt)
end
assert(lastAction == "advance" and state.stage == 1 and state.elapsed == 0, "loop wraps to stage 1")
assert(state.loops == 1, "one full loop counted")
assert(state.buffered == false, "buffer cleared on advance")

-- Full fastest buffered combo = 48 + 50 + 52 = 150 frames = 5.0 s.
local totalFrames = totals[1] + totals[2] + totals[3]
assert(totalFrames == 150)
assert(math.abs(totalFrames * dt - 5.0) < 1e-9)

-- ---- too slow: no tap during hold ends the chain and the next tap starts strike 1 ----
local slow = PickaxeClip.newCombo()
assert(select(1, PickaxeClip.comboTap(slow)) == "start")
local ended = false
for _ = 1, 48 do
	local stepAction = PickaxeClip.comboStep(slow, dt)
	if stepAction == "end" then
		ended = true
	end
end
assert(ended == true, "no tap during hold ends stage 1")
assert(slow.stage == 0 and slow.elapsed == 0 and slow.buffered == false)
action, stage = PickaxeClip.comboTap(slow)
assert(action == "start" and stage == 1, "too slow resets to strike 1, never skips")

-- No skip from stage 2 either: slow is at stage 1 just started.
for _ = 1, 20 do PickaxeClip.comboStep(slow, dt) end
assert(select(1, PickaxeClip.comboTap(slow)) == "buffer")
for _ = 1, 28 do PickaxeClip.comboStep(slow, dt) end
assert(slow.stage == 2, "stage 2 started from buffered stage 1")
for _ = 1, 50 do PickaxeClip.comboStep(slow, dt) end
assert(slow.stage == 0, "stage 2 with no buffered tap ends the chain")
action, stage = PickaxeClip.comboTap(slow)
assert(action == "start" and stage == 1, "stage 2 too slow resets to strike 1")

-- A tap in stage 2 stroke is ignored as well.
for _ = 1, 20 do PickaxeClip.comboStep(slow, dt) end
assert(select(1, PickaxeClip.comboTap(slow)) == "buffer")
for _ = 1, 28 do PickaxeClip.comboStep(slow, dt) end
assert(slow.stage == 2 and slow.buffered == false)
for _ = 1, 10 do PickaxeClip.comboStep(slow, dt) end
action, stage = PickaxeClip.comboTap(slow)
assert(action == "ignore" and stage == 2 and slow.buffered == false, "tap during stage 2 stroke ignored")

print(string.format("COMBO OK totalFrames=%d totalSeconds=%.4f contacts=%s stages=%d,%d,%d loop=1->2->3->1 loops=%d",
	PickaxeClip.COMBO_TOTAL_FRAMES, PickaxeClip.COMBO_TOTAL_SECONDS, PickaxeClip.contactFramesText(),
	totals[1], totals[2], totals[3], state.loops))
'''


class PickaxeComboTest(unittest.TestCase):
    def setUp(self) -> None:
        self.clip_raw = CLIP.read_text(encoding="utf-8")
        self.clip = strip_comments(self.clip_raw)
        self.swing_raw = SWING.read_text(encoding="utf-8")
        self.swing = strip_comments(self.swing_raw)
        self.mine_raw = MINECLIENT.read_text(encoding="utf-8")
        self.mine = strip_comments(self.mine_raw)

    def test_combo_frame_table_and_state_machine_run_in_luau(self) -> None:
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
            path = pathlib.Path(folder) / "combo.spec.luau"
            path.write_text(spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        out = (run.stdout + run.stderr).strip()
        self.assertEqual(0, run.returncode, out)
        self.assertIn("COMBO OK totalFrames=150 totalSeconds=5.0000 contacts=7,7,7 stages=48,50,52 loop=1->2->3->1", out)

    def test_the_frame_table_is_recorded_in_the_shared_clip(self) -> None:
        for line in (
            "PickaxeClip.COMBO_STRIKE_COUNT = 3",
            "PickaxeClip.COMBO_STRIKE_FRAMES = 20",
            "PickaxeClip.COMBO_HOLD_FRAMES = { 28, 30, 32 }",
            "PickaxeClip.COMBO_STAGE_FRAMES = { 48, 50, 52 }",
            "PickaxeClip.COMBO_TOTAL_FRAMES = 150",
            "PickaxeClip.COMBO_TOTAL_SECONDS = 150 / 30",
            "PickaxeClip.COMBO_CONTACT_FRAMES = { 7, 7, 7 }",
            "PickaxeClip.COMBO_FOLLOW_FRAMES = { 12, 13, 14 }",
            "PickaxeClip.COMBO_LOOP = { 2, 3, 1 }",
        ):
            self.assertIn(line, self.clip)
        for name in ('name = "down-and-across"', 'name = "wide roll"', 'name = "short chop"'):
            self.assertIn(name, self.clip)
        # The base clip still has its exact five key rows and contact on frame 7.
        frames = [int(f) for f in re.findall(r"\{ frame = (\d+)", self.clip_raw)]
        self.assertEqual(frames, [0, 4, 7, 12, 20])

    def test_the_swing_reads_the_stage_and_records_the_contact_frame(self) -> None:
        swing = self.swing
        self.assertIn('character:GetAttribute("HG_ComboStage")', swing)
        self.assertIn("PickaxeClip.sampleStrikeR6(state.comboStage, state.elapsed)", swing)
        self.assertIn("PickaxeClip.contactFramesText()", swing)
        self.assertIn('character:SetAttribute("HG_ContactFrame", strike.contactFrame)', swing)
        self.assertIn('character:SetAttribute("HG_ContactFrames", PickaxeClip.contactFramesText())', swing)
        self.assertIn('character:SetAttribute("HG_ComboStage", stage)', swing)
        self.assertIn('character:SetAttribute("HG_ComboName", strike.name)', swing)
        self.assertIn('character:SetAttribute("HG_ImpactFrame", contactFrame)', swing)
        self.assertIn('character:SetAttribute("HG_ImpactStage", stage)', swing)
        self.assertIn('character:SetAttribute("HG_ImpactName", comboName)', swing)
        self.assertIn('character:SetAttribute("HG_ContactWall", contactWall)', swing)
        self.assertIn('character:SetAttribute("HG_SwingStartWall", startedWall)', swing)
        # The blow fires on the strike's own contact time, once, from the PreSimulation clock.
        self.assertIn("if state.elapsed >= (state.contactTime or PickaxeClip.CONTACT_TIME) and not state.fired then", swing)
        self.assertIn("if state.fired then", swing)
        self.assertIn("fireImpact(character, state)", swing)
        self.assertEqual(swing.count("RunService.PreSimulation:Connect"), 1)
        self.assertNotIn("RunService.RenderStepped:Connect", swing)
        # No new camera shake: the opt-in /shake gate is the only camera offset path.
        self.assertIn('player:GetAttribute("HG_CamShake") == true', swing)
        self.assertIn("if shakeOn(character) then\n\t\tcamShake(character)", swing)

    def test_damage_and_dig_wait_for_the_contact_callback_not_the_tap(self) -> None:
        mine = self.mine
        self.assertIn("PickaxeClip.comboTap(combo)", mine)
        self.assertIn("PickaxeClip.comboStep(combo, dt)", mine)
        self.assertIn("PickaxeClip.strike(stage)", mine)
        self.assertIn('target:SetAttribute("HG_ContactFrames", PickaxeClip.contactFramesText())', mine)
        self.assertIn('target:SetAttribute("HG_ContactFrame", row.contactFrame)', mine)
        self.assertIn('target:SetAttribute("HG_ContactTime", row.contactTime)', mine)
        self.assertIn('target:SetAttribute("HG_ComboHold", row.holdFrames)', mine)
        self.assertIn('target:SetAttribute("HG_ComboStageFrames", row.totalFrames)', mine)
        self.assertIn('target:SetAttribute("HG_ComboTotalFrames", PickaxeClip.COMBO_TOTAL_FRAMES)', mine)
        self.assertIn('target:SetAttribute("HG_ComboTotalSeconds", PickaxeClip.COMBO_TOTAL_SECONDS)', mine)
        # One tap path: the old fixed 0.4 s gate is gone; the action and tool hooks still call swing().
        for gone in ("canSwing", "TOOL_GAP", "lastSwingAt", "hasPickaxe", "TOOL_TRAIL", "SwingTrail", "HG_TrailPool"):
            self.assertNotIn(gone, mine)
        self.assertIn('ContextActionService:BindAction("HG_Swing"', mine)
        self.assertIn("asTool.Activated:Connect", mine)
        self.assertIn("asTool.Activated:Connect(function()\n\t\tswing()", mine)
        self.assertIn("local function swing()", mine)
        self.assertIn("local action, stage = PickaxeClip.comboTap(combo)", mine)
        self.assertIn("startStrike(stage)", mine)
        # The combo clock must exist before startStrike calls it, or the first tap throws and never swings.
        forward_at = mine.index("local startComboLoop, stopComboLoop")
        strike_at = mine.index("local function startStrike(stage: number)")
        self.assertLess(forward_at, strike_at, "startStrike still calls combo functions declared after it")
        start_block = mine[strike_at:mine.index("local function swing()", strike_at)]
        self.assertIn("startComboLoop()", start_block)
        self.assertIn("publishCombo(stage, \"active\", false)", start_block)
        self.assertIn("swingArm(function()", start_block)
        self.assertIn("stopComboLoop = function()", mine)
        self.assertIn("startComboLoop = function()", mine)
        self.assertIn("comboConn = RunService.Heartbeat:Connect(comboBeat)", mine)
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

    def test_the_contact_frames_and_slow_rule_are_reported_in_the_client_log(self) -> None:
        mine = self.mine
        self.assertIn('print("[Swing] combo: " .. PickaxeClip.describeCombo())', mine)
        self.assertIn('print(string.format("[Swing] stage %d/3 %s: %d frames at %d fps + %d hold = %d frames', mine)
        self.assertIn('print(string.format("[Swing] tap during stage %d hold: stage %d buffered for the hold end"', mine)
        self.assertIn('print(string.format("[Swing] tap during stage %d stroke: too fast, ignored; no queue and no skipped stage"', mine)
        self.assertIn('print("[Swing] hold ended with no tap: too slow, so this tap starts stage 1 again")', mine)


if __name__ == "__main__":
    unittest.main()
