"""Pass 13 round 13: PickaxeClient.bindTool tears down a reused Tool whose ToolId changes away."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass13Round13Test(unittest.TestCase):
    def test_tool_id_change_detaches_and_unbinds(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bindTool(tool)"):code.index("local function refresh()")]
        self.assertIn('tool:GetAttributeChangedSignal("ToolId"):Connect(function()', fn)
        self.assertIn('if tool:GetAttribute("ToolId") ~= "pickaxe" then', fn)
        self.assertIn("bound[tool] = nil", fn)
        self.assertLess(fn.index('tool:GetAttributeChangedSignal("ToolId"):Connect(function()'), fn.index("tool.Equipped:Connect(function()"))


if __name__ == "__main__":
    unittest.main()
