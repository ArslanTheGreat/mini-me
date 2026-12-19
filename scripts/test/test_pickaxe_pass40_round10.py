"""Pass 40 round 10: MineLifeClient.hookTool refuses a non-Instance tool.

New in pass 40: pass 36 round 4 guarded ToolInput.hookTool and pass 40 round 1 guarded probe inputs; MineLifeClient.hookTool still called IsA on a non-Instance tool.
"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass40Round10Test(unittest.TestCase):
    def test_round_10_guard(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/client/MineLifeClient.luau").read_text(encoding="utf-8"))
        fn = code[code.index('local function hookTool(tool: Instance)'):code.index('local bpConn = nil')]
        self.assertIn('if typeof(tool) ~= "Instance" then', fn)
        self.assertIn('return', fn)
        self.assertIn('if not tool:IsA("Tool") or hooked[tool] then', fn)
        self.assertLess(fn.index('if typeof(tool) ~= "Instance" then'), fn.index('return'))
        self.assertLess(fn.index('return'), fn.index('if not tool:IsA("Tool") or hooked[tool] then'))


if __name__ == "__main__":
    unittest.main()
