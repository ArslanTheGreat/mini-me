"""Pass 34 round 16: PickaxeJuiceClient.bindTool refuses a non-Instance tool"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass34Round16Test(unittest.TestCase):
    def test_round_16_bind_tool_instance(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/PickaxeJuiceClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function bindTool(tool)"):code.index("local function releaseTool()")]
        guard = 'if typeof(tool) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if not tool:IsA("Tool")'))
        block = fn[fn.index(guard):fn.index('if not tool:IsA("Tool")')]
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
