"""Pass 36 round 16: ToolInput.watchTool refuses a non-Instance tool"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round16Test(unittest.TestCase):
    def test_round_16_watch_tool(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/ToolInput.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function watchTool(tool: Instance)"):code.index("local watchedChar: Model? = nil")]
        guard = 'if typeof(tool) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if not tool:IsA("Tool") or watched[tool] then'))
        block = fn[fn.index(guard):fn.index('if not tool:IsA("Tool") or watched[tool] then')]
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
