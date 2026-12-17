"""Pass 15 round 19: PickaxeClient ToolId watcher requests a refresh on every change."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass15Round19Test(unittest.TestCase):
    def test_tool_id_watcher_schedules_refresh(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        self.assertIn("local refreshHook = nil\n\nlocal function bindTool(tool)", code)
        fn = code[code.index("local function bindTool(tool)"):code.index("local function refresh()")]
        watcher = fn[fn.index('idConns[tool] = tool:GetAttributeChangedSignal("ToolId"):Connect(function()'):fn.index("tool.Equipped:Connect(function()")]
        self.assertIn("bound[tool] = nil", watcher)
        self.assertIn("if refreshHook then", watcher)
        self.assertIn("task.defer(refreshHook)", watcher)
        self.assertLess(watcher.index("if tool:GetAttribute(\"ToolId\") ~= \"pickaxe\" then"), watcher.index("if refreshHook then"))
        self.assertLess(watcher.index("bound[tool] = nil"), watcher.index("task.defer(refreshHook)"))
        refresh = code[code.index("local function refresh()"):code.index("local watchedChar = nil")]
        self.assertIn("refreshHook = refresh", refresh)
        self.assertIn("refreshHook = refresh\n\nlocal watchedChar = nil", code)


if __name__ == "__main__":
    unittest.main()
