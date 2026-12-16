"""Round 17 audit guards: MineLifeClient pooled CorePop flash, active-only combo clock, one Backpack hook.

Source-level checks only. No Studio or Play read exists in this workspace.
"""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CLIENT = ROOT / "projects" / "hidden-gems-beta" / "src" / "client"
MINE = CLIENT / "MineLifeClient.luau"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class Round17Audit(unittest.TestCase):
    def test_core_pop_flash_is_pooled(self) -> None:
        text = read(MINE)
        self.assertIn("local function ensureCorePool()", text)
        self.assertIn("local CORE_SLOTS = 2", text)
        self.assertIn("local function popFlash(at, rank)", text)
        self.assertIn('pop.OnClientEvent:Connect(popFlash)', text)
        pop = text[text.index("local function popFlash(at, rank)"):text.index("ensureCorePool()\n\nif remotes")]
        self.assertNotIn("flash:Destroy()", pop)
        self.assertNotIn("Instance.new(\"Part\")", pop)
        self.assertIn("if slot.token == token then", pop)
        self.assertIn("slot.tween:Cancel()", pop)
        self.assertNotIn('flash.CanQuery = false\n\t\t\tflash.Parent = workspace', text)

    def test_pattern_clock_runs_while_swinging_and_until_reset(self) -> None:
        text = read(MINE)
        self.assertIn("local function patternBeat(dt)", text)
        self.assertIn("PickaxeClip.patternStep(pattern, dt)", text)
        self.assertIn("patternConn = RunService.Heartbeat:Connect(patternBeat)", text)
        self.assertIn("local startPatternLoop, stopPatternLoop", text)
        self.assertIn("startPatternLoop = function()", text)
        self.assertIn("stopPatternLoop = function()", text)
        self.assertLess(text.index("local startPatternLoop, stopPatternLoop"),
                        text.index("local function startStrike(stage: number)"),
                        "the pattern clock must be declared before startStrike calls it")
        self.assertIn("if pattern.activeStage == 0 and pattern.nextStage == 1 then\n\t\tstopPatternLoop()", text)
        self.assertNotIn("RunService.Heartbeat:Connect(function(dt)", text)
        start = text[text.index("local function startStrike(stage: number)"):text.index("local function swing()")]
        self.assertIn("startPatternLoop()", start)
        self.assertIn("stopPatternLoop()", start)

    def test_backpack_tool_hook_is_replaced_not_stacked(self) -> None:
        text = read(MINE)
        watch = text[text.index("local function watchTools()"):text.index("watchTools()\nplayer.CharacterAdded")]
        self.assertIn("local bpConn = nil", text)
        self.assertIn("if bpConn then\n\t\t\tbpConn:Disconnect()", watch)
        self.assertIn("bpConn = bp.ChildAdded:Connect(", watch)
        added = text[text.index("player.CharacterAdded:Connect(function(char)"):text.index("return \"MineLifeClient ready\"")]
        self.assertIn("stopPatternLoop()", added)


if __name__ == "__main__":
    unittest.main()
