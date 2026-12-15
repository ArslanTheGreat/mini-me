"""Item 10 Gale - Long Wind: contract, server window, extra air jump, reused SprintWind visuals and bar hook."""

from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
ULTIMATE = SRC / "shared" / "Ultimate.luau"
SERVER = SRC / "server" / "GirlUltimate.luau"
MOVES = SRC / "client" / "PlayerMoves.luau"
WIND = SRC / "client" / "SprintWind.luau"
GALE = SRC / "client" / "GaleWind.luau"
BAR = SRC / "client" / "UltimateBar.luau"


def source(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_comments(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class GaleContractTest(unittest.TestCase):
    def test_contract_has_the_gale_numbers(self) -> None:
        ultimate = source(ULTIMATE)
        gale = re.search(r"Gale = \{(.*?)\n\t\}", ultimate, re.S)
        self.assertIsNotNone(gale)
        row = gale.group(1)
        for text in ("wired = true", 'name = "Long Wind"', 'kind = "wind"',
                     "seams = 0", "radius = 0", "duration = 6.0", "seconds = 6.0",
                     "jumps = 1", "jump = 1"):
            self.assertIn(text, row, text)
        self.assertIn("Ultimate.COOLDOWN = 45", ultimate)
        self.assertIn("cap = 100", ultimate)
        self.assertGreaterEqual(int(re.search(r"Ultimate\.WIRED_FAMILIES = (\d+)", ultimate).group(1)), 5)

    def test_no_speed_change_to_walk_eighteen_or_sprint_twenty_six(self) -> None:
        moves = strip_comments(source(MOVES))
        self.assertIn("local WALK_SPEED = Config.walkSpeed or 18", moves)
        self.assertIn("local SPRINT_SPEED = Config.sprintSpeed or 26", moves)
        self.assertNotIn("WALK_SPEED = 26", moves)
        self.assertNotIn("SPRINT_SPEED = 29", moves)


class GaleServerTest(unittest.TestCase):
    def setUp(self) -> None:
        self.server = source(SERVER)

    def test_server_sets_a_six_second_window_and_one_jump(self) -> None:
        for text in (
            'if row.kind == "wind" or row.kind == "gale" then',
            "local duration = row.duration or row.seconds or 6.0",
            "local jumps = row.jumps or row.jump or 1",
            "local untilAt = now + duration",
            'player:SetAttribute("HG_GaleUntil", untilAt)',
            'player:SetAttribute("HG_GaleJumps", jumps)',
            'player:SetAttribute("HG_GaleWind", true)',
            'player:SetAttribute("HG_GaleJumpUsed", false)',
            'player:SetAttribute("HG_GaleWind", false)',
        ):
            self.assertIn(text, self.server, text)
        self.assertIn("wind %.1f s, air jumps %d, walk 18, sprint 26", self.server)
        self.assertNotIn("WalkSpeed =", self.server)
        self.assertIn("Ultimate.canFire(s.charge, os.clock(), s.readyAt, family)", self.server)
        self.assertIn("s.charge = 0", self.server)
        self.assertIn("s.readyAt = os.clock() + Ultimate.COOLDOWN", self.server)


class GaleClientTest(unittest.TestCase):
    def setUp(self) -> None:
        self.gale = source(GALE)
        self.gale_code = strip_comments(self.gale)
        self.wind = source(WIND)
        self.wind_code = strip_comments(self.wind)
        self.moves = source(MOVES)
        self.bar = source(BAR)

    def test_gale_client_is_its_own_script_and_has_no_parts_or_screen_effect(self) -> None:
        for text in ("Gale.SECONDS = 6.0", "Gale.JUMPS = 1", 'Gale.REUSE = "SprintWind"',
                     'player:SetAttribute("HG_GaleVisualUntil", state.untilAt)',
                     'player:SetAttribute("HG_GaleWindActive", true)',
                     "humanoid.Died:Connect(finish)",
                     "player.CharacterRemoving:Connect(finish)",
                     "task.delay(seconds, finish)"):
            self.assertIn(text, self.gale, text)
        for bad in ("Instance.new", "ScreenGui", "BlurEffect", "ColorCorrection", "Camera",
                    "Shake", "UserInputService", "ParticleEmitter"):
            self.assertNotIn(bad, self.gale_code, bad)

    def test_reuses_sprintwind_emitters_at_full_strength(self) -> None:
        for text in ('player:GetAttribute("HG_GaleUntil")', 'player:GetAttribute("HG_GaleVisualUntil")',
                     "local galeUntil = math.max(", "local function setGaleRate(on: boolean)",
                     "emitter.Rate = count / span", "galeActive = true"):
            self.assertIn(text, self.wind_code, text)
        self.assertEqual(1, self.wind_code.count('Instance.new("ParticleEmitter")'),
                         "Gale must reuse SprintWind rather than make a second particle system")
        self.assertIn('player:SetAttribute("HG_SprintWindGale", galeActive)', self.wind_code)
        for bad in ("ScreenGui", "CurrentCamera", "FieldOfView"):
            self.assertNotIn(bad, self.wind_code, bad)
        self.assertNotIn("BURST_", self.wind_code)
        self.assertNotIn("Config", self.wind_code)

    def test_extra_air_jump_is_one_use_inside_the_window(self) -> None:
        code = strip_comments(self.moves)
        for text in ('player:GetAttribute("HG_GaleUntil")',
                     "local galeExtra = now < galeUntil and not galeJumpUsed and jumpsUsed >= DOUBLE_JUMP.maxJumps",
                     "if jumpsUsed >= DOUBLE_JUMP.maxJumps and not galeExtra then",
                     'player:SetAttribute("HG_GaleJumpUsed", true)',
                     "local jumpsUsed = 0"):
            self.assertIn(text, code, text)
        self.assertIn("DOUBLE_JUMP.maxJumps", code)

    def test_bar_uses_the_existing_control_and_calls_gale_on_fire(self) -> None:
        self.assertIn('require(script.Parent:WaitForChild("GaleWind"))', self.bar)
        self.assertIn('elseif payload.family == "Gale" then', self.bar)
        self.assertIn("GaleWind.play(payload)", self.bar)
        self.assertIn("press.Activated:Connect(fire)", self.bar)
        self.assertIn("Enum.KeyCode.V", self.bar)
        self.assertNotIn("HG_GaleFire", self.bar)
        self.assertNotIn("Instance.new(\"ScreenGui\")", self.gale_code)


if __name__ == "__main__":
    unittest.main()
