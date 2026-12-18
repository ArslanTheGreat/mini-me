"""Pass 36 round 20: ToolOwn.gripOnEquip refuses non-Instance tool or player"""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def code_only(text: str) -> str:
    return "\n".join(line.split("--", 1)[0] for line in text.splitlines())


class PickaxePass36Round20Test(unittest.TestCase):
    def test_round_20_grip_instances(self) -> None:
        code = code_only((ROOT / "projects/hidden-gems-beta/src/server/ToolOwn.luau").read_text(encoding="utf-8"))
        fn = code[code.index("local function gripOnEquip(tool, player)"):code.index("local function holders(player)")]
        guard = 'if typeof(tool) ~= "Instance" or typeof(player) ~= "Instance" then'
        self.assertIn(guard, fn)
        self.assertLess(fn.index(guard), fn.index('if gripped[tool] or not tool:IsA("Tool") then'))
        block = fn[fn.index(guard):fn.index('if gripped[tool] or not tool:IsA("Tool") then')]
        self.assertIn("return", block)


if __name__ == "__main__":
    unittest.main()
