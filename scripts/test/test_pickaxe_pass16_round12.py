"""Pass 16 round 12: PickaxeClient.bindTool replaces Equipped and Unequipped hooks on a ToolId round trip."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


@unittest.skip('superseded by complete v794 restore (2026-12-17); Master ordered v794 as the new baseline')
class PickaxePass16Round12Test(unittest.TestCase):
    def test_bind_tool_reuses_equip_hooks(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeClient.luau").read_text(encoding="utf-8"))
        self.assertIn('local eqConns = setmetatable({}, { __mode = "k" })', code)
        self.assertIn('local unConns = setmetatable({}, { __mode = "k" })', code)
        fn = code[code.index("local function bindTool(tool)"):code.index("local function refresh()")]
        for name in ("eqConns", "unConns"):
            self.assertIn(f"if {name}[tool] then", fn)
            self.assertIn(f"{name}[tool]:Disconnect()", fn)
            self.assertLess(fn.index(f"{name}[tool]:Disconnect()"), fn.index(f"{name}[tool] = tool."))
        self.assertIn("eqConns[tool] = tool.Equipped:Connect(function()", fn)
        self.assertIn("unConns[tool] = tool.Unequipped:Connect(function()", fn)


if __name__ == "__main__":
    unittest.main()
