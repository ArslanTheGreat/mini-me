"""R6 rebuild audit round 3: pickaxe and mining tool path.

Source-level guards only. No Studio or Play read exists in this workspace.
"""

from __future__ import annotations

import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = ROOT / "projects" / "hidden-gems-beta" / "src"
MINE = SRC / "client" / "MineLifeClient.luau"
SWING = SRC / "shared" / "PickaxeSwing.luau"
PICK = SRC / "client" / "PickaxeClient.luau"
JUICE = SRC / "client" / "PickaxeJuiceClient.luau"


def text(path: pathlib.Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_comments(source: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in source.splitlines())


def block(source: str, start: str, end: str) -> str:
    at = source.index(start)
    return source[at:source.index(end, at)]


class R6Round3Audit(unittest.TestCase):
    def test_mine_tool_activated_only_swings_for_pickaxe_and_pattern_text_is_true(self) -> None:
        code = strip_comments(text(MINE))
        hook = block(code, "local function hookTool(tool: Instance)", "\nlocal bpConn")
        self.assertIn('if tool:GetAttribute("ToolId") == "pickaxe" then', hook)
        self.assertIn("swing()", hook[hook.index('if tool:GetAttribute("ToolId") == "pickaxe" then'):])
        raw = text(MINE)
        self.assertNotIn("The buffered sequence loops 1 -> 2 -> 3 -> 1", raw)
        self.assertNotIn("loops 1 -> 2 -> 3 -> 1", raw)
        self.assertNotIn("runs the full 3-hit chain 1 -> 2 -> 3", raw)
        self.assertIn("one hit per click", raw)
        self.assertIn("click 1 straight down, click 2 left diagonal, click 3 right diagonal, click 4 straight down again", raw)

    def test_pickaxe_swing_has_one_global_player_removing_and_clean_release(self) -> None:
        raw = text(SWING)
        code = strip_comments(raw)
        self.assertEqual(1, code.count("Players.PlayerRemoving:Connect"), "one global PlayerRemoving hook")
        self.assertIn("Players.PlayerRemoving:Connect(function(leaving)", code)
        watcher = block(code, "local function watchPlayer(player)", "\nfor _, player in ipairs(Players:GetPlayers())")
        self.assertNotIn("Players.PlayerRemoving:Connect", watcher,
                         "PlayerRemoving must not be connected once per player")
        release = block(code, "function PickaxeSwing.release(character)", "\nfunction PickaxeSwing.attach")
        self.assertIn("if state then", release,
                      "release must not reset a humanoid when no swing is active")
        self.assertLess(release.index("if state then"), release.index("hum.CameraOffset = Vector3.zero"))
        self.assertLess(release.index("if state then"), release.index("hum.Sit = startedSitting"))
        forget = block(code, "local function forget(character)", "\nlocal function watchCharacter")
        self.assertIn("PickaxeSwing.release(character)", forget)
        stop = block(code, "function PickaxeSwing.stop(character)", "\nfunction PickaxeSwing.length")
        self.assertIn("PickaxeSwing.release(character)", stop)
        self.assertIn("state.shoulder.C0 = state.shoulderBaseC0", raw)
        self.assertIn("state.shoulder.Transform = CFrame.identity", raw)

    def test_pickaxe_client_unequip_detaches_old_character_and_delayed_fit_is_stale_safe(self) -> None:
        code = strip_comments(text(PICK))
        self.assertIn('local equippedChar = setmetatable({}, { __mode = "k" })', code)
        self.assertIn("equippedChar[tool] = char", code)
        unequip = block(code, "tool.Unequipped:Connect(function()", "\nlocal function refresh()")
        self.assertIn("equippedChar[tool] or player.Character", unequip)
        self.assertIn("PickaxeSwing.detach(tool", unequip)
        self.assertIn("equippedChar[tool] = nil", unequip)
        self.assertIn("local pendingFit = setmetatable({}, { __mode = \"k\" })", code)
        self.assertIn("if tool.Parent == char and char.Parent and player.Character == char then", code)
        self.assertIn("pendingFit[tool] = nil", code)
        self.assertIn("PickaxeSwing.attach(tool, char)", code)

    def test_round_three_scope_keeps_no_trail_aura_or_new_c0_write(self) -> None:
        for path in (MINE, SWING, PICK, JUICE):
            raw = text(path)
            code = strip_comments(raw)
            for gone in ("SwingTrail", "HG_TrailA", "HG_TrailB", "HG_Slash", "HG_Aura",
                         'Instance.new("Trail")', 'Instance.new("PointLight")'):
                self.assertNotIn(gone, code, f"{path.name}: forbidden trail/aura code returned")
        swing = strip_comments(text(SWING))
        self.assertNotIn(".C0 = CFrame.Angles", swing)
        self.assertNotIn("LeftUpperLeg", swing)
        self.assertNotIn("RightUpperLeg", swing)
        self.assertNotIn("R15", swing)
        mine = strip_comments(text(MINE))
        self.assertNotIn("LeftUpperLeg", mine)
        self.assertNotIn("R15", mine)


if __name__ == "__main__":
    unittest.main()
