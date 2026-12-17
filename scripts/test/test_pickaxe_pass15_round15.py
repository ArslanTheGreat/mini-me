"""Pass 15 round 15: MineLifeClient.hookTool resets the pattern when ToolId changes."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round15Test(unittest.TestCase):
    def test_hook_tool_tool_id_watcher_resets_pattern(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        hook = code[code.index("local function hookTool(tool: Instance)"):code.index("local bpConn = nil")]
        watcher = 'tool:GetAttributeChangedSignal("ToolId"):Connect(function()'
        self.assertIn(watcher, hook)
        callback = hook[hook.index(watcher):hook.index("end)", hook.index(watcher))]
        for expected in ("PickaxeClip.patternReset(pattern)", "stopPatternLoop()", 'publishPattern(0, "idle", false)', "nextSwingAt = 0"):
            self.assertIn(expected, callback)
        self.assertLess(hook.index(watcher), hook.index("asTool.Activated:Connect"))
        self.assertIn("asTool.Equipped:Connect", hook[hook.index(watcher):])


if __name__ == "__main__":
    unittest.main()
