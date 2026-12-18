"""Stamina: 8.0 s sprint, forced walk 18 until full, 0.6 s pause + 6.0 s refill, own bar script.

Reads the real SprintStamina module and runs it with the luau binary when present, then guards the
PlayerMoves wiring and the separate SprintBar LocalScript geometry and HUD text style.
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
STAMINA = SRC / "shared" / "SprintStamina.luau"
BAR = SRC / "client" / "SprintBar.luau"
MOVES = SRC / "client" / "PlayerMoves.luau"
HUD_LAYOUT = SRC / "shared" / "HudLayout.luau"


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


def number(text: str, name: str) -> float:
    match = re.search(rf"\b{name}\s*=\s*(-?[\d.]+)", text)
    if not match:
        raise AssertionError(f"{name} is missing")
    return float(match.group(1))


def rgb(text: str, name: str) -> tuple[int, int, int]:
    match = re.search(rf"\b{name}\s*=\s*Color3\.fromRGB\((\d+),\s*(\d+),\s*(\d+)\)", text)
    if not match:
        raise AssertionError(f"{name} RGB is missing")
    return tuple(int(value) for value in match.groups())


def luau_binary() -> str | None:
    for candidate in (ROOT / ".tools" / "luau", ROOT / ".tools" / "dl" / "luau" / "luau"):
        if candidate.is_file():
            return str(candidate)
    return shutil.which("luau") or shutil.which("luau.exe")


class StaminaTest(unittest.TestCase):
    def setUp(self) -> None:
        self.stamina_raw = STAMINA.read_text(encoding="utf-8")
        self.stamina = strip_comments(self.stamina_raw)
        self.bar_raw = BAR.read_text(encoding="utf-8")
        self.bar = strip_comments(self.bar_raw)
        self.moves_raw = MOVES.read_text(encoding="utf-8")
        self.moves = strip_comments(self.moves_raw)
        self.layout_raw = HUD_LAYOUT.read_text(encoding="utf-8")
        self.layout = strip_comments(self.layout_raw)

    def test_plan_numbers_are_exact(self) -> None:
        self.assertEqual(8.0, number(self.stamina, "sprintSeconds"))
        self.assertEqual(6.0, number(self.stamina, "refillSeconds"))
        self.assertEqual(0.6, number(self.stamina, "pauseSeconds"))
        self.assertEqual(18.0, number(self.stamina, "walkSpeed"))
        self.assertEqual(26.0, number(self.stamina, "sprintSpeed"))
        # Empty-to-full is the 0.6 s pause plus the 6.0 s refill.
        self.assertAlmostEqual(6.6, 0.6 + 6.0, places=9)
        # Drain and refill rates per second, for the report.
        self.assertAlmostEqual(0.125, 1.0 / 8.0, places=9)
        self.assertAlmostEqual(1.0 / 6.0, 1.0 / 6.0, places=9)

    def test_sprint_empties_at_8_seconds_then_walks_until_full(self) -> None:
        binary = luau_binary()
        if not binary:
            self.skipTest("no luau binary: run bash scripts/setup_tools.sh luau")
        body = re.sub(r"\nreturn SprintStamina\s*$", "", self.stamina)
        spec = f"""-- test_stamina: run the real Shared/SprintStamina state machine at 60 fps.
{body}

local C = SprintStamina.CONFIG
assert(C.sprintSeconds == 8.0, "sprint must be 8.0 s")
assert(C.refillSeconds == 6.0, "refill must be 6.0 s")
assert(C.pauseSeconds == 0.6, "pause must be 0.6 s")
assert(C.walkSpeed == 18 and C.sprintSpeed == 26, "walk 18 and sprint 26 must stay")

local dt = 1 / 60
local state = SprintStamina.new()
assert(state.value == 1.0 and state.exhausted == false, "new bar starts full")

-- 8.0 s of held sprint at 60 fps = 480 frames, fully drains on the 480th frame.
local sprintFrames = 0
for _ = 1, 480 do
\tif SprintStamina.step(state, true, dt) then
\t\tsprintFrames += 1
\tend
end
assert(sprintFrames == 480, "expected 480 sprint frames, got " .. tostring(sprintFrames))
assert(state.value == 0.0, "bar must be empty at 8.0 s, got " .. tostring(state.value))
assert(state.exhausted == true, "empty bar must lock sprint")

-- On the next frame, with Shift still held, the player must walk and not sprint.
local lockedSprintFrames = 0
local framesToFull = 0
local full = false
for i = 1, 600 do
\tlocal sprinted = SprintStamina.step(state, true, dt)
\tif sprinted then
\t\tlockedSprintFrames += 1
\tend
\tif not state.exhausted then
\t\tfull = true
\t\tframesToFull = i
\t\tassert(state.value == 1.0, "lock must clear only at full, got " .. tostring(state.value))
\t\tbreak
\tend
\tif i == 300 then
\t\t-- 5.0 s of forced walk with Shift held: 0.6 s pause then 4.4 s refill = 11/15 of the bar.
\t\tassert(state.exhausted == true, "still locked at 5.0 s")
\t\tassert(math.abs(state.value - (4.4 / 6.0)) < 0.002,
\t\t\tstring.format("5.0 s value %.4f", state.value))
\tend
end
assert(lockedSprintFrames == 0, "forced walk must not report a sprint frame, got " .. tostring(lockedSprintFrames))
assert(full == true, "bar must refill after the pause")
local totalSeconds = framesToFull / 60
assert(math.abs(totalSeconds - 6.6) < 0.02,
\tstring.format("empty-to-full %.4f s, expected 6.6 s", totalSeconds))
assert(state.value == 1.0 and state.exhausted == false, "full bar clears the lock")
local resumed = SprintStamina.step(state, true, dt)
assert(resumed == true, "a full bar allows sprint again")
assert(state.value < 1.0, "sprint drains again after the lock clears")

-- A 0.6 s pause gives no refill; the next 0.1 s gives 0.1/6 of the bar.
local partial = SprintStamina.new()
for _ = 1, 120 do
\tSprintStamina.step(partial, true, dt)
end
assert(math.abs(partial.value - 0.75) < 0.002, string.format("2.0 s value %.4f", partial.value))
assert(partial.exhausted == false, "2.0 s does not lock")
for _ = 1, 36 do
\tSprintStamina.step(partial, false, dt)
end
assert(math.abs(partial.value - 0.75) < 0.002, "no refill during the 0.6 s pause")
for _ = 1, 6 do
\tSprintStamina.step(partial, false, dt)
end
assert(math.abs(partial.value - (0.75 + 0.1 / 6.0)) < 0.002,
\tstring.format("10%% pause refill %.4f", partial.value))

SprintStamina.reset(partial)
assert(partial.value == 1.0 and partial.exhausted == false and partial.pause == 0.0 and partial.sprinting == false,
\t"reset returns a full, unlocked bar")

print(string.format("STAMINA OK sprint=%.1fs lockedWalkFrames=%d emptyToFull=%.3fs value5s=%.4f",
\t8.0, 0, totalSeconds, 4.4 / 6.0))
"""
        with tempfile.TemporaryDirectory() as folder:
            path = pathlib.Path(folder) / "stamina.spec.luau"
            path.write_text(spec, encoding="utf-8")
            run = subprocess.run([binary, str(path)], cwd=folder, capture_output=True, text=True, timeout=30)
        out = (run.stdout + run.stderr).strip()
        self.assertEqual(0, run.returncode, out)
        self.assertIn("STAMINA OK sprint=8.0s lockedWalkFrames=0", out)
        match = re.search(r"emptyToFull=([\d.]+)", out)
        self.assertIsNotNone(match, out)
        self.assertAlmostEqual(6.6, float(match.group(1)), delta=0.02)

    def test_player_moves_uses_stamina_and_keeps_speeds_burst_and_camera(self) -> None:
        code = self.moves
        self.assertIn('require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("SprintStamina"))', code)
        self.assertIn("local stamina = SprintStamina.new()", code)
        self.assertIn("SprintStamina.reset(stamina)", code)
        self.assertIn("local wantsSprint = requested and allowed", code)
        self.assertIn("local staminaSprint = SprintStamina.step(stamina, wantsSprint, dt)", code)
        self.assertIn("local want = wantsSprint and staminaSprint", code)
        self.assertIn('player:SetAttribute("HG_Stamina", value)', code)
        self.assertIn('player:SetAttribute("HG_StaminaSeconds", seconds)', code)
        self.assertIn('player:SetAttribute("HG_StaminaExhausted", exhausted)', code)
        self.assertIn('player:SetAttribute("HG_StaminaSprinting", sprinting)', code)
        self.assertIn('player:SetAttribute("HG_Sprint", active)', code)

        # Speeds, burst and no-backward rule untouched from Pass 308.
        self.assertIn("local WALK_SPEED = Config.walkSpeed or 18", code)
        self.assertIn("local SPRINT_SPEED = Config.sprintSpeed or 26", code)
        self.assertIn("local BURST_SPEED = SPRINT_SPEED", code)
        self.assertNotIn("BURST_SPEED = SPRINT_SPEED + 3", code)
        self.assertIn("local BURST_TIME = 0.25", code)
        self.assertIn("local BURST_HOLD = 0.20", code)
        self.assertIn("local BACKWARD_DOT = -0.2", code)
        self.assertIn("local function burstSpeed(left)", code)
        self.assertIn("return BURST_SPEED", code)
        self.assertIn("return BURST_SPEED + (SPRINT_SPEED - BURST_SPEED) * smooth", code)
        self.assertEqual(1, code.count("workspace.CurrentCamera"), "camera reads only the unchanged sprint dot")
        self.assertIn("hum.WalkSpeed = speed", code)
        self.assertEqual(1, code.count("hum.WalkSpeed ="), "PlayerMoves stays the only WalkSpeed writer here")
        # At empty the sprint branch gets want=false and writes walk 18 (WALK_SPEED), never another speed.
        step = code[code.index("local function stepSprint(dt)"): code.index("local function press(on)")]
        self.assertIn("local want = wantsSprint and staminaSprint", step)
        self.assertIn("local speed = WALK_SPEED", step)
        self.assertNotIn("if stamina.exhausted then", step)

    def test_bar_is_its_own_script_and_floats_at_plan_geometry(self) -> None:
        raw = self.bar_raw
        self.assertIn("StarterPlayer/StarterPlayerScripts/BetaClient/SprintBar (LocalScript)", raw)
        self.assertNotIn("HudClient", self.bar)
        self.assertNotIn("HudClient", self.stamina)
        self.assertIn('require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("HudLayout"))', self.bar)
        self.assertIn('require(ReplicatedStorage:WaitForChild("Shared"):WaitForChild("SprintStamina"))', self.bar)

        config = re.search(r"SprintBar\.CONFIG\s*=\s*\{(.*?)\n\}\n", self.bar_raw, re.S)
        self.assertIsNotNone(config, "SprintBar.CONFIG is missing")
        cfg = strip_comments(config.group(1))
        self.assertEqual(4.0, number(cfg, "width"))
        self.assertEqual(48.0, number(cfg, "height"))
        self.assertEqual(2.2, number(cfg, "offsetRight"))
        self.assertEqual(0.4, number(cfg, "offsetUp"))
        self.assertEqual((255, 255, 255), rgb(cfg, "white"))
        self.assertEqual((0, 0, 0), rgb(cfg, "track"))
        self.assertGreater(number(cfg, "trackTransparency"), 0.0)
        self.assertEqual(11.0, number(self.layout, "Font"))
        self.assertEqual(8.0, number(self.layout, "Radius"))
        self.assertIn("font = Enum.Font.BuilderSansBold", cfg)
        self.assertEqual(14.0, number(cfg, "textSize"))
        self.assertGreaterEqual(number(cfg, "textSize"), 12.0, "UI contract 12 px text floor")
        self.assertGreaterEqual(number(cfg, "labelWidth"), 44.0)
        self.assertEqual((22, 19, 22), rgb(cfg, "textBackground"))
        self.assertIn("textCorner = HudLayout.Radius", cfg)
        self.assertIn('secondsFormat = "%.1fs"', cfg)

        # UDim2.fromOffset is pixels at every viewport, including 720 x 1280: 4 px wide, 48 px tall.
        self.assertIn("billboard.Size = UDim2.fromOffset(CONFIG.width, CONFIG.height)", self.bar)
        self.assertIn("billboard.StudsOffset = Vector3.new(CONFIG.offsetRight, CONFIG.offsetUp, 0)", self.bar)
        self.assertIn('billboard.Name = "StaminaBar"', self.bar)
        self.assertIn("billboard.Parent = gui", self.bar)
        self.assertIn('gui.Name = "HG_SprintBar"', self.bar)
        self.assertIn("gui.Parent = playerGui", self.bar)
        # World pass 13 rounds 1-5 (e5839569) wraps the root lookup in pcall.
        self.assertIn("local okChar, root = pcall(function()", self.bar)
        self.assertIn('return character and character:FindFirstChild("HumanoidRootPart")', self.bar)
        self.assertIn("if not okChar then", self.bar)
        self.assertIn("billboard.Adornee = root", self.bar)
        self.assertIn('track.Name = "Track"', self.bar)
        self.assertIn('fill.Name = "Fill"', self.bar)
        self.assertIn("fill.BackgroundColor3 = CONFIG.white", self.bar)
        self.assertIn("fill.AnchorPoint = Vector2.new(0, 1)", self.bar)
        self.assertIn("fill.Position = UDim2.new(0, 0, 1, 0)", self.bar)
        self.assertIn("fill.Size = UDim2.new(1, 0, value, 0)", self.bar)
        self.assertIn('label.Name = "Seconds"', self.bar)
        self.assertIn("label.Font = CONFIG.font", self.bar)
        self.assertIn("label.TextSize = CONFIG.textSize", self.bar)
        self.assertIn("label.BackgroundColor3 = CONFIG.textBackground", self.bar)
        self.assertIn('local corner = Instance.new("UICorner")', self.bar)
        self.assertIn("corner.CornerRadius = UDim.new(0, CONFIG.textCorner)", self.bar)
        self.assertIn("local function finiteNumber(value, fallback)", self.bar)
        self.assertIn("local text = string.format(CONFIG.secondsFormat, seconds)", self.bar)
        self.assertIn("seconds = math.clamp(seconds, 0, MAX_SECONDS)", self.bar)
        self.assertIn("label.Text = text", self.bar)
        self.assertIn("local value = finiteNumber(tonumber(player:GetAttribute(\"HG_Stamina\")), 1)", self.bar)
        self.assertIn("local seconds = finiteNumber(tonumber(player:GetAttribute(\"HG_StaminaSeconds\")), value * MAX_SECONDS)", self.bar)

        # White, thin, no flourish, no camera change and no WalkSpeed write in the bar script.
        self.assertNotIn("TweenService", self.bar)
        self.assertNotIn("TweenInfo", self.bar)
        self.assertNotIn("CurrentCamera", self.bar)
        self.assertNotIn("WalkSpeed", self.bar)
        self.assertNotIn('FindFirstChildOfClass("Humanoid")', self.bar)


if __name__ == "__main__":
    unittest.main()
