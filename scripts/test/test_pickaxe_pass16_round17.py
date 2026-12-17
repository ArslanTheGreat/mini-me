"""Pass 16 round 17: MineLifeClient ToolId watcher stops a live swing arm on the character."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round17Test(unittest.TestCase):
    def test_tool_id_watcher_stops_live_swing(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        hook = code[code.index("local function hookTool(tool: Instance)"):code.index("local bpConn = nil")]
        watcher = 'tool:GetAttributeChangedSignal("ToolId"):Connect(function()'
        callback = hook[hook.index(watcher):hook.index("end)", hook.index(watcher))]
        stop = "PickaxeSwing.stop(liveChar)"
        self.assertIn("local liveChar = player.Character", callback)
        self.assertIn("if liveChar then", callback)
        self.assertIn(stop, callback)
        self.assertLess(callback.index(stop), callback.index("PickaxeClip.patternReset(pattern)"))


if __name__ == "__main__":
    unittest.main()
