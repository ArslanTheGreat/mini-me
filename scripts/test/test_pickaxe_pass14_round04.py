"""Pass 14 round 4: PickaxeClient reuses one ToolId watcher when a tool rebinds."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass14Round04Test(unittest.TestCase):
    def test_rebind_replaces_tool_id_watcher(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        self.assertIn('local idConns = setmetatable({}, { __mode = "k" })', code)
        fn = code[code.index("local function bindTool(tool)"):code.index("local function refresh()")]
        self.assertIn("idConns[tool]:Disconnect()", fn)
        self.assertIn('idConns[tool] = tool:GetAttributeChangedSignal("ToolId"):Connect(function()', fn)
        self.assertLess(fn.index("idConns[tool]:Disconnect()"), fn.index('idConns[tool] = tool:GetAttributeChangedSignal'))
        self.assertLess(fn.index('idConns[tool] = tool:GetAttributeChangedSignal'), fn.index("tool.Equipped:Connect(function()"))


if __name__ == "__main__":
    unittest.main()
